#!/usr/bin/env python3
"""Acrescenta um framework por linguagem ao Content/frameworks.json:
Python→Flask, C#→Blazor, Java→Quarkus, Rust→Actix, C++→Qt.

Mesmo formato dos outros tracks: 2 módulos × 8 questões, 4 opções reais,
explicação em todas e 5 parágrafos de leitura por módulo.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "CodeQuest" / "Content" / "frameworks.json"

# (pergunta, resposta correta, [3 distratores], explicação)
Q = 0


def questions(items):
    out = []
    for i, (prompt, correct, wrongs, explanation) in enumerate(items, start=1):
        pos = i % 4
        choices = list(wrongs[:pos]) + [correct] + list(wrongs[pos:])
        out.append({
            "id": f"extra-q-{i}-{prompt[:12].lower().replace(' ', '-')}",
            "prompt": prompt,
            "choices": choices,
            "correctIndex": pos,
            "explanation": explanation,
            "xpReward": 15,
        })
    return out


def module(mid, title, description, reading, items, prefix):
    qs = questions(items)
    for i, q in enumerate(qs, start=1):
        q["id"] = f"{prefix}-{i}"
    return {
        "id": mid,
        "title": title,
        "description": description,
        "reading": reading,
        "questions": qs,
    }


NEW = [
    {
        "id": "flask",
        "name": "Flask",
        "icon": "Fk",
        "accentColor": "#489EFF",
        "language": "Python",
        "tagline": "The small Python web framework: routes, templates and sessions with very little ceremony.",
        "modules": [
            module("flask-m1", "Routes and views",
                   "Register a handler, read the request and answer with a template.",
                   ["A decorator such as @app.route('/about') binds a URL to the function below it; "
                    "the function is called a view and its return value becomes the HTTP response.",
                    "Flask reads data from the request object: request.args holds the query string, "
                    "request.form holds submitted form fields and request.json holds a JSON body.",
                    "url_for('profile', id=7) builds the URL from the endpoint name, so you can rename "
                    "a route without editing every link in the templates.",
                    "render_template('page.html', items=items) loads a file from the templates folder "
                    "and passes variables into it; Jinja decides how they are displayed.",
                    "A view can return a string, a tuple (body, status), a dict (serialised as JSON) "
                    "or a Response object - all of them satisfy the same Responder convention."],
                   [("@app.route('/') does what?", "Registers the function below as the handler for that path",
                     ["Creates a new Flask application", "Adds a route to the web server configuration file",
                      "Renders the home template immediately"],
                     "The decorator registers the endpoint in Flask's URL map; the function runs when that path is requested."),
                    ("What does request.args.get('q') read?", "The query-string parameter q",
                     ["A JSON body field", "A form field sent by POST", "A response header"],
                     "request.args is the query string (the part after '?'); request.form and request.json are different sources."),
                    ("What does url_for('home') return?", "The URL built for the endpoint named home",
                     ["The view function itself", "The HTTP status of the home page", "The name of the template file"],
                     "url_for reverses the URL map: given an endpoint name it produces the path, keeping links stable."),
                    ("Where are templates looked up by default?", "In a templates folder next to the app",
                     ["In the Python standard library", "In the static folder", "In the browser cache"],
                     "Flask uses a templates directory for Jinja files and a static directory for CSS, JS and images."),
                    ("What does abort(404) do?", "Raises an HTTP exception that becomes a 404 response",
                     ["Stops the Flask process", "Returns the string '404'", "Redirects to the home page"],
                     "abort raises werkzeug's NotFound; Flask catches it and renders the 404 page."),
                    ("A view returns a dict in modern Flask. What happens?", "It is serialised to a JSON response",
                     ["Flask raises a TypeError", "The dict is printed to the console", "The keys become response headers"],
                     "Returning a dict is shorthand for a JSON body with the correct content type."),
                    ("What is the job of request.method?", "Tells which HTTP verb the client used",
                     ["Returns the URL of the request", "Returns the server port", "Returns the response status"],
                     "request.method is GET, POST, PUT, ... and is usually checked to decide what to do."),
                    ("Why use a blueprint?", "To group related routes so they can be reused and mounted with a prefix",
                     ["To cache the responses", "To connect to a database automatically", "To start a second process"],
                     "Blueprints are a collection of routes and handlers that can be registered on an app under a URL prefix.")],
                   "flask-m1"),
            module("flask-m2", "Sessions, config and errors",
                   "Keep per-user state, read configuration and control what happens when things fail.",
                   ["The session object is a signed cookie stored on the client: Flask can read it but the "
                    "user cannot change it without invalidating the signature. Do not put secrets in it.",
                    "g is request-local storage. Use it for objects created in before_request and reused "
                    "by the view, such as a database connection; it is discarded at the end of the request.",
                    "@app.errorhandler(404) registers a function that turns an HTTP exception into a "
                    "custom response, so every route shares the same error format.",
                    "jsonify converts Python values into a JSON response; returning a dict does the same "
                    "in current Flask, but jsonify makes the intent explicit.",
                    "app.config holds settings such as SECRET_KEY and DEBUG. Values can come from a file "
                    "or environment variables, keeping code free of deployment-specific data."],
                   [("Where is the default Flask session stored?", "In a signed cookie on the client",
                     ["In the Flask source code", "In a server-side file by default", "In the browser's local storage only"],
                     "The cookie contains the data and a signature; Flask trusts it only if the signature is valid."),
                    ("What is g for?", "Request-local storage shared by hooks and the view",
                     ["Global variables shared by all users", "The application configuration", "A template engine"],
                     "g lives for one request only, which makes it safe for per-request objects."),
                    ("What does @app.errorhandler(404) register?", "A function that builds the response for 404 errors",
                     ["A new route at /404", "A database constraint", "A command-line flag"],
                     "Error handlers centralise the response for one status code or exception class."),
                    ("What does before_request do?", "Runs a function before every request",
                     ["Runs once when the app starts", "Runs after the response is sent", "Replaces the view function"],
                     "Before-request functions are the usual place for authentication and for opening resources stored on g."),
                    ("Why set SECRET_KEY?", "To sign cookies and other security-sensitive data",
                     ["To enable debug mode", "To increase the server speed", "To choose the template folder"],
                     "Without a strong secret key the session signature can be forged."),
                    ("What does flash('saved') do?", "Stores a one-time message to show on the next request",
                     ["Writes a log line", "Sends an email", "Returns an HTTP 500"],
                     "flash uses the session; templates normally read the message with get_flashed_messages()."),
                    ("What does jsonify return?", "A Response with a JSON body and the right content type",
                     ["A Python dictionary unchanged", "A redirect", "A rendered HTML template"],
                     "jsonify serialises the value and sets application/json."),
                    ("Why keep config out of the source?", "Settings differ between development and production",
                     ["Python cannot read files", "Templates need a database", "Flask forbids hardcoded strings"],
                     "Environment variables and config objects let the same code run in different environments.")],
                   "flask-m2"),
        ],
    },
    {
        "id": "blazor",
        "name": "Blazor",
        "icon": "Bz",
        "accentColor": "#5B4AC4",
        "language": "C#",
        "tagline": "Build interactive web UIs in C# - components, events and parameters instead of a JS framework.",
        "modules": [
            module("blazor-m1", "Components and rendering",
                   "Understand .razor files, parameters and what causes a re-render.",
                   ["A component is a .razor file: markup on top, an @code block with C# fields, methods "
                    "and parameters. It compiles to a .NET class that renders a fragment of HTML.",
                    "[Parameter] marks a property the parent component can set, the same way an HTML "
                    "attribute is set. Parameters should be treated as read-only inside the child.",
                    "An event such as @onclick=\"Increment\" runs a C# method. Blazor re-renders the "
                    "component afterwards, updating only the parts of the DOM that changed.",
                    "@bind gives two-way binding: it sets the value from the parent and writes back on "
                    "change, which is the usual pattern for form inputs.",
                    "StateHasChanged() asks Blazor to re-render now. It is needed when state changes "
                    "outside the normal event flow, for example after a timer callback."],
                   [("What is a .razor file?", "A component with markup and an optional @code block",
                     ["A razor-pages layout file", "A CSS stylesheet", "A database migration"],
                     "Blazor components are .razor files compiled into .NET classes."),
                    ("What does [Parameter] do?", "Allows the parent component to set that property",
                     ["Makes the field static", "Marks the property as private", "Creates a database column"],
                     "Parameters flow from parent to child; children should not mutate them directly."),
                    ("When does Blazor re-render after a button click?", "After the event handler finishes",
                     ["Only when the page is refreshed manually", "Every 60 frames", "Only after a navigation"],
                     "Event handlers trigger a render automatically; the diff updates the DOM."),
                    ("What does @bind provide?", "Two-way binding between a field and a UI input",
                     ["A one-way data flow only", "A CSS class", "A network request"],
                     "@bind writes on change as well as reading the current value."),
                    ("Why call StateHasChanged()?", "To render after state changed outside a normal event",
                     ["To reload the browser page", "To register a new service", "To save to the database"],
                     "External callbacks (timers, external events) do not trigger a render on their own."),
                    ("What is @onclick?", "A binding from a DOM click to a C# method",
                     ["A CSS selector", "A compile-time constant", "A database command"],
                     "Event directives wire DOM events to component methods."),
                    ("Where does OnInitializedAsync run?", "When the component is first initialised",
                     ["On every click", "Only at application shutdown", "Inside the browser's CSS engine"],
                     "It is the usual place to load data asynchronously before the first render."),
                    ("Why use a key in a list of components?", "To preserve component identity across re-renders",
                     ["To sort the list alphabetically", "To hide the component", "To increase the font size"],
                     "Without a key, Blazor may reuse the wrong component instance when the list changes.")],
                   "blazor-m1"),
            module("blazor-m2", "Hosting and shared state",
                   "Server vs WebAssembly, cascading values and browser interop.",
                   ["Blazor Server keeps the component tree on the server and sends UI updates over a "
                    "SignalR connection; the browser stays thin and the code never leaves the server.",
                    "Blazor WebAssembly downloads the .NET runtime and the app into the browser. It runs "
                    "client-side, so it works offline after the first load but payloads are larger.",
                    "[CascadingParameter] receives a value from an ancestor component without every "
                    "intermediate component having to pass it along - ideal for themes or the current user.",
                    "IJSRuntime invokes JavaScript functions from C# when a capability is not available "
                    "in .NET, such as the clipboard or a third-party browser API.",
                    "EditForm plus a validation component binds a model, validates it and shows errors, "
                    "without writing the validation loop by hand."],
                   [("Where do Blazor Server components run?", "On the server, over a SignalR connection",
                     ["In the browser only", "In the database", "In a service worker"],
                     "The server holds the component tree and sends small UI diffs to the browser."),
                    ("What is different in Blazor WebAssembly?", "The app and .NET runtime run in the browser",
                     ["It needs a permanent server connection", "It cannot use C#", "It always uses SQL Server"],
                     "WebAssembly apps run client-side after download, which changes payload and offline behaviour."),
                    ("What does [CascadingParameter] receive?", "A value supplied by an ancestor component",
                     ["A query string value", "A CSS variable", "A compiler option"],
                     "Cascading values avoid passing the same parameter through every level of the tree."),
                    ("What is IJSRuntime for?", "Calling JavaScript functions from C#",
                     ["Running SQL queries", "Reading appsettings.json", "Compiling Razor files"],
                     "JS interop bridges the gap when a browser API has no .NET equivalent."),
                    ("What does EditForm provide?", "Model binding and validation for forms",
                     ["A database migration tool", "A layout manager", "A HTTP client"],
                     "EditForm coordinates the model, validation messages and submit handling."),
                    ("What is NavigationManager used for?", "Reading and changing the browser URL",
                     ["Managing database connections", "Rendering components", "Loading CSS"],
                     "It exposes the current URI and NavigateTo for in-app navigation."),
                    ("What is a RenderFragment?", "A reusable piece of markup that a component can render",
                     ["A database view", "A CSS media query", "A JSON payload"],
                     "RenderFragments let components accept markup as content."),
                    ("Why implement IDisposable in a component?", "To release subscriptions and other resources",
                     ["To make the component static", "To change its markup", "To force a re-render"],
                     "Event subscriptions and timers must be detached when the component is removed.")],
                   "blazor-m2"),
        ],
    },
    {
        "id": "quarkus",
        "name": "Quarkus",
        "icon": "Qk",
        "accentColor": "#4695EB",
        "language": "Java",
        "tagline": "Kubernetes-native Java: fast startup, build-time work and CDI without the heavy container.",
        "modules": [
            module("quarkus-m1", "Boot, config and CDI",
                   "Why Quarkus starts fast and how beans and configuration are wired.",
                   ["Quarkus moves as much work as possible to build time: dependency injection, "
                    "proxy generation and configuration parsing happen when the app is built, not on every start.",
                    "quarkus:dev runs the app in development mode with live reload: change a file, "
                    "refresh the browser and the running application picks it up.",
                    "Configuration comes from application.properties, system properties and environment "
                    "variables. @ConfigProperty injects a value straight into a field or constructor.",
                    "CDI manages beans. @ApplicationScoped creates one bean for the app, @RequestScoped "
                    "one per HTTP request and @Dependent one per injection point.",
                    "A native executable built with GraalVM starts in milliseconds and uses less memory, "
                    "at the cost of a slower build and reflection configuration."],
                   [("What does quarkus:dev give you?", "Live reload during development",
                     ["A production database", "A faster JVM", "Automatic deployment to Kubernetes"],
                     "Dev mode watches sources and restarts only what changed."),
                    ("Where does Quarkus do most of its work?", "At build time",
                     ["At every HTTP request", "Only at shutdown", "Inside the browser"],
                     "Build-time processing is the reason startup and memory use are low."),
                    ("What does @ConfigProperty inject?", "A value from the configuration sources",
                     ["A REST endpoint", "A new database table", "An HTTP request header"],
                     "It binds application.properties or an environment variable into a field."),
                    ("Scope of @ApplicationScoped?", "One bean instance for the whole application",
                     ["One per request", "One per injection point", "One per thread"],
                     "Avoid mutable per-user state in an application-scoped bean."),
                    ("What builds a native executable?", "GraalVM native-image",
                     ["javac alone", "The Maven compiler plugin only", "The JVM JIT at runtime"],
                     "Native images ahead-of-time compile the app and its dependencies."),
                    ("Which file holds default configuration?", "application.properties",
                     ["pom.xml only", "index.html", "Dockerfile"],
                     "Quarkus reads application.properties and can override values with environment variables."),
                    ("What is CDI in Quarkus?", "The dependency injection container",
                     ["The HTTP server", "The build tool", "The database driver"],
                     "CDI creates beans and injects their dependencies, with scopes."),
                    ("Which property changes the HTTP port?", "quarkus.http.port",
                     ["quarkus.server.listen", "server.address", "http.bind"],
                     "The quarkus.http.* namespace configures the embedded HTTP server.")],
                   "quarkus-m1"),
            module("quarkus-m2", "REST endpoints and data",
                   "Expose JSON endpoints, persist entities and handle failures.",
                   ["JAX-RS annotations define the resource: @Path on the class, @GET or @POST on the "
                    "method, @PathParam for a path segment and @QueryParam for the query string.",
                    "Quarkus uses Jackson or JSON-B to turn a returned object into JSON, so a resource "
                    "method can work with plain Java records or DTOs.",
                    "Panache is an opinionated layer over Hibernate ORM: an entity can expose static "
                    "find/list methods and a repository interface can be implemented by Spring Data-style derived queries.",
                    "@Transactional wraps a method in one database transaction; a runtime exception "
                    "rolls it back, which keeps related writes consistent.",
                    "SmallRye Health exposes /q/health/ready and /q/health/live, the endpoints a "
                    "Kubernetes probe uses to decide whether to send traffic to the pod."],
                   [("@PathParam reads what?", "A segment captured in the route path",
                     ["The request body", "A query parameter", "An HTTP header"],
                     "In /users/{id}, the {id} value is the @PathParam."),
                    ("What turns a returned object into JSON?", "The Jackson or JSON-B message body writer",
                     ["The JVM garbage collector", "The build plugin", "The HTTP connector"],
                     "Message body writers serialise the returned value into the response body."),
                    ("What does Panache add?", "Simpler JPA entities and repositories with static CRUD helpers",
                     ["A new HTTP server", "A JavaScript runtime", "A caching proxy"],
                     "Panache reduces the boilerplate around Hibernate ORM entities and queries."),
                    ("What does @Transactional guarantee?", "One transaction, rolled back on a runtime exception",
                     ["The method runs faster", "The method is retried forever", "The database is locked globally"],
                     "The interceptor starts a transaction before the method and commits or rolls back after it."),
                    ("Where are readiness probes exposed?", "/q/health/ready",
                     ["/healthz", "/actuator/health", "/status"],
                     "SmallRye Health provides the /q/health endpoints used by Kubernetes probes."),
                    ("What is @RegisterRestClient for?", "Calling another HTTP service as a typed client",
                     ["Registering a new route", "Reading a properties file", "Starting a database"],
                     "The REST client extension generates an implementation of the annotated interface."),
                    ("Why return a DTO instead of an entity?", "It decouples the API from the persistence model",
                     ["Entities cannot be serialised", "DTOs are faster to compile", "It is required by CDI"],
                     "A DTO avoids leaking columns and lazy relations that do not belong in the public API."),
                    ("What does @POST usually imply in a resource?", "A JSON body is deserialised into the parameter",
                     ["A redirect to the home page", "An empty response always", "A database rollback"],
                     "The message body reader converts the request body into the declared Java type.")],
                   "quarkus-m2"),
        ],
    },
    {
        "id": "actix",
        "name": "Actix Web",
        "icon": "Ac",
        "accentColor": "#E95420",
        "language": "Rust",
        "tagline": "A fast Rust web framework built on the actor model, tokio and tower middleware.",
        "modules": [
            module("actix-m1", "Server and handlers",
                   "Start a server, register routes and return typed responses.",
                   ["HttpServer::new takes a factory closure that builds an App for each worker thread. "
                    "The closure must be Send because it can run on several threads.",
                    "App::new().route(\"/items\", web::get().to(list)) attaches a handler to a path and "
                    "method. Routes are tried in registration order.",
                    "A handler is an async function whose arguments implement FromRequest and whose "
                    "return type implements Responder - StatusCode, Json<T>, String and tuples all do.",
                    "#[actix_web::main] expands to a tokio main function. Tokio supplies the async "
                    "runtime that drives the handlers.",
                    "Middleware such as Logger or Cors is added with wrap (whole app) or wrap_data "
                    "for scopes; tower layers run around the request."],
                   [("What does HttpServer::new receive?", "A closure that builds an App per worker",
                     ["A SQL connection string", "A compiled binary", "A list of HTML templates"],
                     "The factory is called for each worker thread, so it must be Send + Clone."),
                    ("What does web::get().to(list) do?", "Registers list as the handler for GET on that path",
                     ["Returns an HTTP 200 immediately", "Creates a GET database table", "Renames the route"],
                     "A Route combines a guard (method) with a handler."),
                    ("Which trait must a handler's return type implement?", "Responder",
                     ["Serialize", "Clone", "Display"],
                     "Responder converts the value into an HttpResponse."),
                    ("What does #[actix_web::main] do?", "Starts a tokio runtime for the server",
                     ["Compiles the project in release mode", "Opens a browser", "Creates a SQLite database"],
                     "It is an attribute macro wrapping the async main function in a runtime."),
                    ("What does web::Path<T> extract?", "Typed path parameters",
                     ["The request body", "Response headers", "A database row"],
                     "Path deserialises the captured segments into a tuple or struct with serde."),
                    ("How do you answer with JSON and a status?", "Return (StatusCode::CREATED, Json(item))",
                     ["Return a HashMap", "Print to stdout", "Call response.json() on the server"],
                     "Tuples of (status, responder) are themselves responders."),
                    ("What does middleware::Logger add?", "Request logging around the app",
                     ["A new route", "A database pool", "An HTML parser"],
                     "Logger records method, path, status and duration for each request."),
                    ("Why register routes in order?", "The first matching route handles the request",
                     ["Routes are sorted by name", "The last one always wins", "Order does not matter"],
                     "Actix walks the route table in registration order and stops at the first match.")],
                   "actix-m1"),
            module("actix-m2", "Extractors, state and errors",
                   "Share state, consume bodies and turn errors into responses.",
                   ["web::Data<T> wraps shared state in an Arc internally; cloning the Data for a "
                    "handler only bumps a reference count, it does not clone the state itself.",
                    "An extractor that consumes the body - Json<T>, Bytes, String - must be the last "
                    "argument of a handler, because the body can only be read once.",
                    "A custom error type becomes a response by implementing ResponseError. It decides "
                    "the status code and the body instead of leaking a Debug print.",
                    "App::wrap applies middleware to the whole app; Scope groups routes under a prefix "
                    "and can have its own middleware and guards.",
                    "Returning Result<T, E> from a handler works because both sides are responders: "
                    "Ok becomes the success response and Err goes through the error's ResponseError."],
                   [("Why is web::Data cheap to clone?", "It wraps an Arc and only bumps a counter",
                     ["It copies the whole state", "It uses a static global", "It serialises the state"],
                     "Arc gives shared ownership; each handler gets a cheap handle."),
                    ("Where must Json<T> appear in a handler?", "As the last argument",
                     ["First", "Anywhere", "It cannot be an argument"],
                     "It consumes the body, so no extractor may need the body after it."),
                    ("How does a custom error become a response?", "Implement ResponseError",
                     ["Implement Display", "Derive Clone", "Register it in Cargo.toml"],
                     "ResponseError maps the error into a status code and body."),
                    ("What does App::wrap do?", "Adds middleware to the whole application",
                     ["Wraps the state in an Arc", "Creates a new route", "Changes the server port"],
                     "wrap applies a tower layer around every request handled by that App."),
                    ("What does Scope provide?", "A prefix and shared configuration for a group of routes",
                     ["A second server process", "A database transaction", "A JSON schema"],
                     "Scopes keep large apps modular by nesting routers under a path."),
                    ("What does Query<T> extract?", "Typed query-string parameters",
                     ["The request body", "Response cookies", "The user's session"],
                     "Query deserialises the query string into a struct with serde."),
                    ("What happens with Result<T, E> in a handler?", "Ok and Err are both converted to responses",
                     ["It panics on Err", "It returns 200 with null", "It aborts the server"],
                     "Responder is implemented for Result when both variants are responders."),
                    ("Why use web::Bytes?", "To read the raw body without deserialising",
                     ["To read a configuration file", "To send a redirect", "To clone the state"],
                     "Bytes is the raw body extractor and, like Json, must come last.")],
                   "actix-m2"),
        ],
    },
    {
        "id": "qt",
        "name": "Qt",
        "icon": "Qt",
        "accentColor": "#41CD52",
        "language": "C++",
        "tagline": "The C++ framework for desktop GUIs: signals, slots, an event loop and a rich widget set.",
        "modules": [
            module("qt-m1", "Signals and slots",
                   "How objects communicate without knowing each other's implementation.",
                   ["A signal is a member function declared under signals:. You only declare it; "
                    "the meta-object compiler (moc) generates the implementation.",
                    "A slot is an ordinary member function that can be connected to a signal. The "
                    "sender does not need to know which slots are listening.",
                    "QObject::connect(sender, &Sender::clicked, receiver, &Receiver::save) establishes "
                    "the link. emit clicked() triggers every connected slot.",
                    "A direct connection calls the slot synchronously in the emitting thread; a queued "
                    "connection posts the call to the receiver's event loop, which is how cross-thread signals work.",
                    "Objects form a parent-child tree: deleting a parent deletes its children, which "
                    "removes the need to manually delete every widget."],
                   [("What is a signal in Qt?", "A declared function whose implementation moc generates",
                     ["A C++ exception", "A thread", "A widget layout"],
                     "You declare signals under 'signals:' and moc writes the emission code."),
                    ("What is a slot?", "A member function that can be connected to a signal",
                     ["A special kind of constructor", "A compiler directive", "A database column"],
                     "Slots are normal C++ functions with meta-object information attached."),
                    ("What does emit do?", "Triggers a signal so connected slots run",
                     ["Deletes an object", "Starts a new process", "Paints a widget"],
                     "emit is a macro that calls the generated signal implementation."),
                    ("When is a queued connection used?", "When sender and receiver live in different threads",
                     ["Only for buttons", "Only at application startup", "When the slot is private"],
                     "Queued connections post an event to the receiver's event loop, so the call happens on its thread."),
                    ("What does Q_OBJECT enable?", "The meta-object features: signals, slots and properties",
                     ["Automatic memory allocation", "C++20 coroutines", "Network access"],
                     "moc processes classes with Q_OBJECT to generate meta-object code."),
                    ("What does disconnect do?", "Removes a previously created signal-slot connection",
                     ["Deletes the receiver", "Stops the event loop", "Renames the signal"],
                     "Disconnecting prevents future emissions from reaching that slot."),
                    ("Can a lambda be used as a slot?", "Yes - connect can take a functor",
                     ["No, only member functions", "Only in Qt 4", "Only with Q_OBJECT"],
                     "The function-pointer connect syntax accepts any callable with a compatible signature."),
                    ("What happens when a parent widget is deleted?", "Its children are deleted too",
                     ["Children leak", "Children move to the root", "Nothing happens to them"],
                     "QObject ownership deletes children recursively, which simplifies GUI cleanup.")],
                   "qt-m1"),
            module("qt-m2", "Event loop and widgets",
                   "What keeps a GUI alive, how widgets are laid out and how drawing happens.",
                   ["QApplication::exec() starts the event loop. The loop waits for events (mouse, "
                    "keyboard, timers, posted calls) and dispatches them to the right object until quit().",
                    "QWidget is the base class for visible UI elements. A widget with no parent becomes "
                    "a top-level window; layouts manage the position and size of child widgets.",
                    "QLayout (QVBoxLayout, QHBoxLayout, QGridLayout) arranges widgets and reacts to "
                    "resizing, instead of hard-coding pixel coordinates.",
                    "QTimer emits timeout() periodically. It is the usual way to poll, animate or "
                    "defer work to the next turn of the event loop.",
                    "To draw custom content you subclass a widget and override paintEvent, using a "
                    "QPainter. Long work belongs in a worker thread, never in paintEvent."],
                   [("What does QApplication::exec() do?", "Starts the event loop and blocks until quit",
                     ["Compiles the UI files", "Creates a database", "Opens a network socket"],
                     "The event loop is the heart of a Qt GUI application."),
                    ("What does a layout manager do?", "Positions and resizes child widgets automatically",
                     ["Draws text", "Manages threads", "Serialises JSON"],
                     "Layouts replace fixed coordinates and adapt to window size."),
                    ("Which widget becomes a top-level window?", "A widget created without a parent",
                     ["Every QWidget", "Only QMainWindow", "Only QDialog"],
                     "A widget with no parent is a window; with a parent it is embedded in that parent."),
                    ("What does QTimer::timeout mean?", "The timer's interval has elapsed",
                     ["The window was closed", "A slot threw an exception", "The widget was painted"],
                     "Connect timeout() to a slot to run code periodically."),
                    ("Where do you draw custom graphics?", "Override paintEvent and use QPainter",
                     ["In the constructor only", "In main()", "In a QSettings file"],
                     "paintEvent is called whenever the widget needs repainting; QPainter does the drawing."),
                    ("Why not do heavy work in paintEvent?", "It blocks the UI thread and makes the app freeze",
                     ["QPainter forbids it", "Widgets cannot call functions there", "It uses too much memory"],
                     "Paint callbacks must be fast; long tasks belong in a worker thread."),
                    ("What is the model/view pattern in Qt?", "A model supplies data to views that display it",
                     ["A way to connect signals", "A layout manager", "A build system"],
                     "QAbstractItemModel separates data from presentation, so several views can share a model."),
                    ("Which thread may touch widgets?", "The GUI thread",
                     ["Any thread", "Only the main thread at startup", "Only worker threads"],
                     "Qt widgets are not thread-safe; use signals and slots to communicate with the GUI thread.")],
                   "qt-m2"),
        ],
    },
]


def main() -> None:
    data = json.loads(OUT.read_text(encoding="utf-8"))
    known = {f["id"] for f in data["frameworks"]}
    for framework in NEW:
        if framework["id"] in known:
            continue
        data["frameworks"].append(framework)
        print(f"+ {framework['id']}: {len(framework['modules'])} módulos, "
              f"{sum(len(m['questions']) for m in framework['modules'])} questões")

    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total_q = sum(len(m["questions"]) for f in data["frameworks"] for m in f["modules"])
    print(f"total: {len(data['frameworks'])} frameworks, {total_q} questões")


if __name__ == "__main__":
    main()
