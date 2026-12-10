"""Conteudo do track Qt (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Signals and slots",
        "description": "How objects communicate without knowing each other's implementation.",
        "reading": [
            "QObject provides signals and slots: a signal announces that something happened, a slot is any callable that reacts. connect() wires them, and the sender never needs a reference to the receiver's type.",
            "The Q_OBJECT macro generates the meta-object code that makes this possible, so a class with signals must be built through the Qt tools. The connection can be disconnected, and the receiver is tracked so a destroyed object stops receiving.",
        ],
        "why": "Signals and slots are the reason a Qt UI stays decoupled: the button does not know the database, and the model does not know the view. Getting the connection type right is what makes the same pattern safe across threads.",
        "use_cases": [
            ("UI events", "A button's clicked signal calls a slot on the window."),
            ("Model changes", "A model emits dataChanged and the view repaints only that row."),
        ],
        "sections": [
            (
                "A connection with the function pointer syntax",
                "The compiler checks the signatures, which catches a mismatch at build time.",
                '''class Counter : public QObject {
    Q_OBJECT
public:
    explicit Counter(QObject *parent = nullptr) : QObject(parent) {}

signals:
    void changed(int value);

public slots:
    void increment() {
        ++m_value;
        emit changed(m_value);
    }

private:
    int m_value = 0;
};

connect(button, &QPushButton::clicked, counter, &Counter::increment);
connect(counter, &Counter::changed, label, [label](int v) {
    label->setText(QString::number(v));
});''',
                "Each click increments the counter and updates the label",
            ),
            (
                "One signal, several receivers",
                "Connections are one-to-many; the order of invocation follows the connection order.",
                '''connect(slider, &QSlider::valueChanged, spin, &QSpinBox::setValue);
connect(slider, &QSlider::valueChanged, progress, &QProgressBar::setValue);''',
                "Moving the slider updates both widgets",
            ),
        ],
        "mistakes": [
            (
                "Forgetting Q_OBJECT",
                "The meta-object code is missing, so connect fails at runtime with a warning and the signal never arrives.",
                "Add Q_OBJECT to every QObject subclass with signals or slots and rerun the build.",
            ),
            (
                "Connecting a lambda with the wrong capture",
                "Capturing a widget by value copies a pointer that may dangle, or captures this beyond its lifetime.",
                "Capture what you need by pointer with a context object, so Qt disconnects when the context dies.",
            ),
        ],
        "challenge": (
            "Why does the slot never run?",
            "connect(button, &QPushButton::clicked, this, &Window::save) compiles and the slot never fires. What is the first thing to check?",
            "A connection can fail silently at runtime.",
            "Read the warning at startup: the class is missing Q_OBJECT, or the signal/slot signature does not match.",
        ),
        "key_points": [
            "QObject provides signals, slots and the meta-object.",
            "Q_OBJECT is required for a class with signals.",
            "connect() with function pointers is checked at compile time.",
            "A connection can have many receivers.",
            "Passing a context object disconnects automatically on destruction.",
        ],
        "questions": [
            ("What does a signal do?", "Announces an event to every connected slot", ["Calls one hard-coded method", "Returns a value to the caller", "Starts the event loop"], "A signal is a declaration with no implementation; the meta-object calls the connected slots when it is emitted.", 0),
            ("Why is the Q_OBJECT macro needed?", "It generates the meta-object code for signals and slots", ["It makes the class copyable", "It enables the event loop", "It links Qt Core"], "Without it the class has no meta-object, so connect cannot find the signal at runtime.", 1),
            ("What happens when the receiver is destroyed?", "The connection is removed automatically", ["The next emit crashes", "The slot runs on a dangling pointer", "The sender is deleted"], "QObject tracks the receiver, so a destroyed object is disconnected and a queued call is discarded.", 2),
            ("Which syntax catches a signature mismatch at compile time?", "The function-pointer form of connect", ["The SIGNAL/SLOT macros", "A string name lookup", "The invokeMethod form only"], "The pointer form is type-checked by the compiler, unlike the older string-based macros.", 3),
            ("What does emit do?", "Invokes the connected slots for that signal", ["Queues a network message", "Creates a new thread", "Blocks until the slots finish"], "emit is a marker; the generated code walks the connections and calls them.", 1),
            ("How do you connect a lambda to a signal?", "Pass the lambda as the receiver callable with a context object", ["Use SIGNAL() and SLOT()", "Override event()", "Call the signal directly"], "The context object ties the connection lifetime to a QObject, which is the safe way to use a lambda.", 2),
            ("Can one signal be connected to several slots?", "Yes, every connected slot is called", ["No, only one connection is allowed", "Only with a queued connection", "Only for the first receiver"], "Connections form a list per signal, and each one is invoked in order.", 3),
            ("What is the difference between a signal and a slot?", "A signal is emitted, a slot is called in response", ["A signal returns a value, a slot does not", "A slot can only be a member function", "They are the same thing"], "The direction of the call is the difference: the sender emits, the receiver's slot reacts.", 0),
        ],
    },
    {
        "title": "Event loop and widgets",
        "description": "What keeps a GUI alive, how widgets are laid out and how drawing happens.",
        "reading": [
            "QApplication::exec starts the event loop: it waits for events, dispatches each one to the target object and repaints widgets that were invalidated. Without the loop the window appears and never responds.",
            "A widget is a rectangle with a parent, a size policy and a paint event. Layouts compute the geometry, and update() schedules a repaint instead of painting immediately.",
        ],
        "why": "A frozen window is the classic Qt bug: work that blocks the loop, or a widget that is painted directly instead of through update(). Knowing the loop explains both symptoms.",
        "use_cases": [
            ("Responsive UI", "Long work goes to a worker so the loop keeps processing clicks."),
            ("Custom drawing", "paintEvent with QPainter draws the widget content on demand."),
        ],
        "sections": [
            (
                "A minimal application",
                "main creates the app, builds the window and hands control to the loop.",
                '''#include <QApplication>
#include <QLabel>

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    QLabel label("Hello Qt");
    label.show();
    return app.exec();
}''',
                "A window appears and stays responsive until it is closed",
            ),
            (
                "Scheduling work on the loop",
                "The timer callback runs on the loop, so the UI is never blocked by a sleep.",
                '''QTimer::singleShot(0, this, [this] {
    statusLabel->setText("Ready");
});

connect(&m_timer, &QTimer::timeout, this, &Window::refresh);
m_timer.start(1000);''',
                "The label updates on the next loop iteration, not inside the constructor",
            ),
        ],
        "mistakes": [
            (
                "Doing long work in a slot",
                "The event loop cannot dispatch or repaint until the slot returns, so the window freezes.",
                "Move the work to a worker thread or break it into chunks scheduled on the loop.",
            ),
            (
                "Calling paintEvent directly",
                "Painting outside a paint event uses the wrong backing store and produces artefacts.",
                "Call update() and let the loop deliver the paint event.",
            ),
        ],
        "challenge": (
            "Why is the window white while it works?",
            "A slot reads a large file and the window stops repainting until it finishes. Why, and what is the cheapest fix?",
            "The loop is blocked; painting is also delivered by the loop.",
            "Move the read to a worker thread, or process it in chunks with a timer, so the loop stays free.",
        ),
        "key_points": [
            "exec runs the event loop.",
            "Events are dispatched to the target object.",
            "update() schedules a paint event.",
            "Long work in a slot freezes the UI.",
            "Timers are delivered through the loop.",
        ],
        "questions": [
            ("What does QApplication::exec do?", "Runs the event loop until the app quits", ["Shows the main window", "Compiles the UI files", "Creates the widgets"], "It processes events and returns the exit code when quit is called.", 0),
            ("What does QWidget::update() do?", "Schedules a repaint for the next loop iteration", ["Repaints immediately", "Resizes the widget", "Deletes the widget"], "The paint event is delivered by the loop, which coalesces several updates into one.", 1),
            ("Why does a long slot freeze the window?", "The loop cannot dispatch events or repaints until it returns", ["The slot holds a mutex", "The CPU is too slow", "The window is hidden"], "A GUI thread that is busy cannot process input or paint, which the user sees as a freeze.", 2),
            ("What is a widget's parent used for?", "Ownership and geometry: the parent deletes the child and positions it", ["Thread affinity only", "Signal connection", "Style inheritance only"], "The parent-child tree manages destruction and the coordinate system.", 3),
            ("What is the purpose of a layout?", "Computes the geometry of its children when the widget resizes", ["Draws the widgets", "Owns the widgets", "Handles signals"], "A layout replaces manual coordinates and reacts to size changes and size hints.", 1),
            ("What does a size policy control?", "How a widget grows or shrinks inside a layout", ["The font size", "The parent", "The paint order"], "Expanding, fixed and preferred policies decide how the extra space is distributed.", 2),
            ("How is a paint event triggered?", "By update(), an expose event or a resize", ["Only by a direct call", "By a signal", "By the event loop at startup only"], "The window system and update() invalidate the region, and the loop delivers the paint event.", 3),
            ("What does QLabel::setText cause?", "An update of the label's geometry and a repaint", ["An immediate paint", "A new window", "An event loop restart"], "The widget invalidates itself and the loop repaints at the right moment.", 0),
        ],
    },
    {
        "title": "Layouts and item models",
        "description": "Share space with layouts and show data through QAbstractItemModel instead of widgets per row.",
        "reading": [
            "Layouts distribute space according to size hints and size policies. Nesting a QVBoxLayout inside a QHBoxLayout is how a form with a growing editor and a fixed sidebar is built.",
            "The model/view architecture keeps the data out of the widget. A QAbstractTableModel implements rowCount, columnCount and data, and QTableView asks for what is visible instead of storing a widget per row.",
        ],
        "why": "A QTableWidget with ten thousand items is slow and memory-hungry, while the same data in a model scrolls smoothly. Knowing where the data lives is what makes a Qt app scale.",
        "use_cases": [
            ("Settings dialogs", "A form layout keeps labels and fields aligned on every platform."),
            ("Large tables", "A model with a QSortFilterProxyModel sorts and filters without copying."),
        ],
        "sections": [
            (
                "A layout with a growing area",
                "Stretch factors decide where the extra space goes.",
                '''auto *layout = new QHBoxLayout;
layout->addWidget(sidebar);          // fixed width
layout->addWidget(editor, 1);        // takes the remaining space
sidebar->setSizePolicy(QSizePolicy::Fixed, QSizePolicy::Expanding);
setLayout(layout);''',
                "Resizing the window grows the editor and keeps the sidebar at its width",
            ),
            (
                "A table model",
                "The view asks for cells; the model answers from its own container.",
                '''class ItemModel : public QAbstractTableModel {
public:
    int rowCount(const QModelIndex & = {}) const override { return m_rows.size(); }
    int columnCount(const QModelIndex & = {}) const override { return 2; }

    QVariant data(const QModelIndex &index, int role) const override {
        if (role != Qt::DisplayRole) return {};
        const auto &row = m_rows.at(index.row());
        return index.column() == 0 ? row.name : row.price;
    }

    void append(const Item &item) {
        beginInsertRows({}, m_rows.size(), m_rows.size());
        m_rows.append(item);
        endInsertRows();
    }

private:
    QVector<Item> m_rows;
};''',
                "Appending a row notifies the view, which repaints only the new row",
            ),
        ],
        "mistakes": [
            (
                "Mutating the model data without the begin/end calls",
                "The view is not told about the change, so it shows stale rows or crashes on the next scroll.",
                "Wrap inserts, removals and resets in the matching begin/end methods, or emit dataChanged.",
            ),
            (
                "Using QTableWidget for a large dynamic dataset",
                "One widget per cell costs memory and defeats the view's virtualisation.",
                "Use QTableView with a model, so only visible cells are painted.",
            ),
        ],
        "challenge": (
            "Why does the table show nothing after an append?",
            "A row is added to the vector and the table stays empty. What is missing?",
            "The view only reacts to notifications.",
            "beginInsertRows and endInsertRows around the mutation, or the model must emit the right signals.",
        ),
        "key_points": [
            "Layouts compute geometry from size hints and policies.",
            "Stretch factors distribute the extra space.",
            "A model exposes rowCount, columnCount and data.",
            "begin/end calls keep the view in sync.",
            "Only visible cells are queried.",
        ],
        "questions": [
            ("What decides how a widget grows inside a layout?", "Its size policy and the stretch factor", ["Its font", "Its parent", "Its palette"], "The policy says whether the widget can expand, and the stretch factor shares the space.", 0),
            ("Which methods must a QAbstractTableModel implement?", "rowCount, columnCount and data", ["paintEvent and resizeEvent", "insert and remove", "show and hide"], "The view calls them to learn the shape and the content.", 1),
            ("What must wrap an insertion into the model?", "beginInsertRows and endInsertRows", ["update and repaint", "connect and disconnect", "lock and unlock"], "The pair tells the view the range that is about to change, so it can update its state correctly.", 2),
            ("Which role does a table view use for the shown text?", "Qt::DisplayRole", ["Qt::ToolTipRole", "Qt::CheckStateRole", "Qt::SizeHintRole"], "data() returns the text for DisplayRole, while other roles supply decoration, colour or tooltips.", 3),
            ("Why is QTableView better than QTableWidget for large data?", "It only asks the model for the visible cells", ["It draws with a faster brush", "It stores rows in a database", "It avoids layouts"], "Virtualisation keeps the memory and paint cost proportional to the screen, not to the dataset.", 1),
            ("What does a QSortFilterProxyModel add?", "Sorting and filtering on top of a source model", ["A database connection", "A second window", "A paint cache"], "It sits between the view and the model and exposes a reordered, filtered view without changing the data.", 2),
            ("What happens when a model emits dataChanged?", "The view repaints the affected cells", ["The model is rebuilt", "The view closes", "The data is saved"], "The signal carries the range and the roles, so the repaint is limited to what changed.", 3),
            ("What is the point of nesting layouts?", "Composing complex forms from simple pieces", ["Improving paint performance", "Sharing widgets between windows", "Replacing the model"], "Each layout solves one axis or one region, and the combination stays readable.", 0),
        ],
    },
    {
        "title": "Threads and queued connections",
        "description": "Move work off the GUI thread and pass results back through the event loop.",
        "reading": [
            "Widgets belong to the GUI thread. Work that blocks goes to a QThread, usually by moving a worker QObject with moveToThread, so the worker's slots run on that thread.",
            "A signal emitted from one thread to a slot in another uses a queued connection automatically: the arguments are copied into an event and delivered when the receiver's loop runs. Direct connections run in the emitting thread.",
        ],
        "why": "The rule is simple and constantly broken: no widget is touched off the GUI thread, and no long call runs on it. Queued connections are the supported way to cross the boundary safely.",
        "use_cases": [
            ("File processing", "A worker reads and parses while the window stays responsive."),
            ("Network clients", "A worker owns a socket and reports results to the UI."),
        ],
        "sections": [
            (
                "A worker on its own thread",
                "The worker has no parent, is moved to the thread, and communicates by signals.",
                '''class Worker : public QObject {
    Q_OBJECT
public slots:
    void process(const QString &path) {
        const auto result = heavyParse(path);
        emit finished(result);
    }
signals:
    void finished(const Result &result);
};

auto *thread = new QThread(this);
auto *worker = new Worker;            // no parent: it will move
worker->moveToThread(thread);
connect(thread, &QThread::finished, worker, &QObject::deleteLater);
connect(this, &Window::startWork, worker, &Worker::process);
connect(worker, &Worker::finished, this, &Window::showResult);
thread->start();

emit startWork(path);''',
                "process runs on the worker thread; showResult runs on the GUI thread",
            ),
            (
                "Choosing the connection type",
                "Auto picks queued across threads; a direct connection would run the slot on the emitting thread.",
                '''connect(worker, &Worker::finished, this, &Window::showResult,
        Qt::QueuedConnection);   // explicit, never touches widgets from the worker''',
                "The slot is invoked by the GUI thread's event loop",
            ),
        ],
        "mistakes": [
            (
                "Subclassing QThread and putting the work in run()",
                "The thread object lives in the creating thread, so its slots and children do not behave as expected.",
                "Use a worker QObject moved to a plain QThread and communicate with signals.",
            ),
            (
                "Touching a widget from a worker",
                "Qt widgets are not thread-safe, and the failure is a crash or a corrupted paint.",
                "Send the result by signal and update the widget in a slot on the GUI thread.",
            ),
        ],
        "challenge": (
            "Why does the result arrive on the wrong thread?",
            "A signal from the worker is connected with Qt::DirectConnection and the slot updates a label. What is wrong?",
            "The connection type decides the thread.",
            "A direct connection runs the slot on the worker thread; use Auto or Queued so the GUI thread executes it.",
        ),
        "key_points": [
            "Widgets only on the GUI thread.",
            "moveToThread plus signals is the usual worker pattern.",
            "Auto becomes queued across threads.",
            "Arguments are copied for a queued call.",
            "Do not parent a worker you intend to move.",
        ],
        "questions": [
            ("Which thread may touch a QWidget?", "The GUI thread", ["The worker thread", "Any thread with a lock", "The thread that created the parent"], "Widgets are not thread-safe, so updates must be delivered through the event loop.", 0),
            ("What does moveToThread change?", "The thread affinity of the object and its slots", ["The parent of the object", "The GUI thread", "The connection type of existing signals"], "After the move, the object's event handling and queued slots run on the target thread.", 1),
            ("What connection type is used across threads with Auto?", "Queued", ["Direct", "BlockingQueued always", "Unique"], "Auto checks the thread affinity and queues the call when the threads differ.", 2),
            ("Why must a worker not have a parent before moveToThread?", "A parented object cannot be moved to another thread", ["The parent deletes it immediately", "It loses its signals", "It runs on the GUI thread anyway"], "The parent-child relationship ties the object to a thread, so the move fails.", 3),
            ("What happens to the arguments of a queued call?", "They are copied into the event", ["They are passed by reference", "They are ignored", "They are serialised to disk"], "The copy is what makes the call safe after the emitting function returns.", 1),
            ("How is a worker deleted after the thread finishes?", "Connect QThread::finished to deleteLater", ["Delete it in the slot", "Let the thread own it", "Call delete from another thread"], "deleteLater schedules the deletion on the worker's thread, which is the safe moment.", 2),
            ("What does BlockingQueuedConnection do?", "Queues the call and waits for it to finish", ["Calls directly", "Skips the event loop", "Queues without waiting"], "It blocks the caller until the receiver runs the slot, which deadlocks if both are the same thread.", 3),
            ("Why can a long-running task not stay on the GUI thread?", "It blocks the event loop and freezes the window", ["It uses too much memory", "It breaks signals", "It disables timers"], "Input and painting are delivered by the loop, so the window cannot respond while it is busy.", 0),
        ],
    },
    {
        "title": "CMake, resources and deployment",
        "description": "Build the app with CMake, embed files as resources and ship the right libraries.",
        "reading": [
            "Qt 6 projects use CMake: find_package(Qt6 COMPONENTS Widgets), qt_standard_project_setup and qt_add_executable. The meta-object compiler and the resource compiler run as part of the build.",
            "The resource system embeds files into the binary under a :/ prefix, so icons and QML are available without an installation step. Deployment copies the Qt libraries and plugins next to the executable with windeployqt, macdeployqt or linuxdeploy.",
        ],
        "why": "An app that runs from the build folder but not on another machine is nearly always a missing plugin or a path that pointed into the source tree. The build and the deployment are part of the product.",
        "use_cases": [
            ("Icons and translations", "A .qrc file embeds them and the code loads :/icons/save.svg."),
            ("Windows distribution", "windeployqt copies the DLLs and the platform plugin into the folder."),
        ],
        "sections": [
            (
                "A CMakeLists for a widget app",
                "qt_standard_project_setup enables the automatic tools; the target lists the sources.",
                '''cmake_minimum_required(VERSION 3.21)
project(notes LANGUAGES CXX)

find_package(Qt6 REQUIRED COMPONENTS Widgets)
qt_standard_project_setup()

qt_add_executable(notes
    main.cpp
    mainwindow.cpp
    mainwindow.h
)

target_link_libraries(notes PRIVATE Qt6::Widgets)''',
                "cmake --build build produces notes.exe with the meta-object code generated",
            ),
            (
                "Embedded resources",
                "The alias is the path used in code, independent of the disk layout.",
                '''<!-- resources.qrc -->
<RCC>
  <qresource prefix="/">
    <file alias="icons/save.svg">assets/save.svg</file>
  </qresource>
</RCC>

<!-- code -->
QIcon icon(":/icons/save.svg");''',
                "The icon loads even when the assets folder is not shipped",
            ),
        ],
        "mistakes": [
            (
                "Loading assets with a relative filesystem path",
                "The path depends on the working directory, so the app fails when launched from elsewhere.",
                "Embed the file as a resource or resolve it from QCoreApplication::applicationDirPath.",
            ),
            (
                "Shipping the executable without the platform plugin",
                "The app starts and immediately reports that the platform plugin could not be loaded.",
                "Run the deployment tool for the target platform, which copies the plugins too.",
            ),
        ],
        "challenge": (
            "Why does it fail on the other machine?",
            "The app runs on the build machine and shows \"could not find the Qt platform plugin windows\" elsewhere. What is missing?",
            "The plugins live next to the Qt installation, not next to the exe.",
            "Run windeployqt on the release build, which copies the platform plugin and the needed DLLs.",
        ),
        "key_points": [
            "Qt 6 builds with CMake and find_package(Qt6).",
            "qt_add_executable handles the executable target.",
            "The meta-object compiler runs as part of the build.",
            "Resources are embedded under the :/ prefix.",
            "Deployment copies the libraries and the plugins.",
        ],
        "questions": [
            ("Which CMake call finds the Qt modules?", "find_package(Qt6 REQUIRED COMPONENTS Widgets)", ["include(Qt)", "link_libraries(Qt)", "add_subdirectory(qt)"], "The package provides the imported targets such as Qt6::Widgets that the executable links against.", 0),
            ("What generates the meta-object code?", "The meta-object compiler, run by the build", ["The linker", "The resource compiler", "The application at startup"], "AUTOMOC, enabled by qt_standard_project_setup, scans the headers and compiles the generated files.", 1),
            ("How is an embedded resource referenced in code?", "With the :/ prefix", ["With a relative path", "With file:/// only", "With qrc:/// on all platforms"], "The resource system mounts the files under :, so the path is independent of the working directory.", 2),
            ("Which tool deploys a Qt app on Windows?", "windeployqt", ["macdeployqt", "linuxdeploy", "cmake --install only"], "It copies the DLLs, the plugins and the translations next to the executable.", 3),
            ("Why does a missing platform plugin stop the app?", "Qt cannot create a window without the platform integration", ["The binary is corrupt", "The resources are missing", "The compiler version is wrong"], "The qwindows plugin is what talks to the operating system, so Qt aborts with that message.", 1),
            ("What is the advantage of embedding assets?", "No external files and no path problems at runtime", ["Smaller binaries", "Faster compilation", "Automatic translation"], "The data travels inside the binary, which removes a class of deployment failures.", 2),
            ("What does target_link_libraries(notes PRIVATE Qt6::Widgets) do?", "Adds the include paths and the libraries of the module", ["Copies the DLLs", "Runs the app", "Generates the moc files"], "The imported target carries everything the compiler and linker need for that module.", 3),
            ("Why build a Release configuration for distribution?", "It is optimised and has no debug runtime dependency", ["It compiles faster", "It includes the sources", "It disables the plugins"], "A debug build depends on the debug runtime, which the target machine usually does not have.", 0),
        ],
    },
]
