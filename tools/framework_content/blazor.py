"""Conteudo do track Blazor (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Components and rendering",
        "description": "Read a .razor file as C#, pass parameters and know what triggers a re-render.",
        "reading": [
            "A .razor file compiles to a C# class that builds a render tree. Markup and an @code block share one class, and anything in the markup becomes a call on the render tree builder.",
            "A component renders when its parameters change, when an event handler returns or when StateHasChanged is called. Understanding that list prevents both stale screens and render loops.",
        ],
        "why": "Blazor looks like HTML with C# inside, but it is a component tree with an explicit render trigger. Knowing which actions re-render is what makes the difference between a UI that updates and one that silently does not.",
        "use_cases": [
            ("Reusable widgets", "A card or badge component takes parameters and is used across pages."),
            ("Page composition", "A page component renders several smaller components with data from a service."),
        ],
        "sections": [
            (
                "A component with a parameter",
                "@code declares the class members; [Parameter] marks what the parent may pass.",
                '''@* ItemBadge.razor *@
<span class="badge">@Text</span>

@code {
    [Parameter, EditorRequired]
    public string Text { get; set; } = "";

    [Parameter]
    public int Count { get; set; }
}''',
                "<ItemBadge Text=\"new\" /> renders <span class=\"badge\">new</span>",
            ),
            (
                "When the UI updates",
                "The handler awaits, then Blazor re-renders; the flag avoids needless work.",
                '''<button @onclick="Increment">+</button>
<p>@count</p>

@code {
    private int count;

    private void Increment() => count++;
}''',
                "Each click re-renders the component and the paragraph shows the new value",
            ),
        ],
        "mistakes": [
            (
                "Changing a field from outside a handler and expecting an update",
                "Blazor only re-renders on known triggers, so a timer callback or an external event leaves the screen stale.",
                "Call StateHasChanged on the right thread, or invoke the work through InvokeAsync.",
            ),
            (
                "Rendering a huge list without @key",
                "Blazor diffs by position, so inserted rows make every following component re-render with the wrong data.",
                "Add @key with a stable identifier so the diff follows identity, not position.",
            ),
        ],
        "challenge": (
            "Why is the counter stuck?",
            "A component starts a Task that increments a field after two seconds. The value changes but the page still shows 0. What is missing?",
            "The change happened outside any Blazor-triggered event.",
            "The task must call InvokeAsync(StateHasChanged) on the renderer's dispatcher, otherwise no re-render happens.",
        ),
        "key_points": [
            ".razor compiles to a C# component class.",
            "[Parameter] exposes values to the parent.",
            "Render happens on parameter change, event completion and StateHasChanged.",
            "@key keeps list identity stable during the diff.",
            "Background work must marshal back to the dispatcher.",
        ],
        "questions": [
            ("What does a .razor file become after compilation?", "A C# class that builds a render tree", ["An HTML file served statically", "A JavaScript module", "A Razor Page with a controller"], "Markup turns into render-tree calls inside a generated component class, which is why C# and markup share scope.", 0),
            ("How does a parent pass a value to a child component?", "A property marked [Parameter]", ["A static field", "A constructor argument", "A query string value"], "Parameters are the component contract; the parent sets them in markup and Blazor assigns them before rendering.", 1),
            ("Which action does not by itself trigger a re-render?", "A field changed by an unrelated background task", ["A parameter set by the parent", "An event handler returning", "Calling StateHasChanged"], "The renderer reacts to known events; a change made elsewhere needs an explicit StateHasChanged on the dispatcher.", 2),
            ("Why add @key to items in a loop?", "It lets the diff follow item identity instead of position", ["It sorts the list", "It caches the rendering", "It enables two-way binding"], "Without a key, an insertion shifts every later item and Blazor reuses the wrong component state.", 3),
            ("What is the render tree?", "An in-memory description of the UI that Blazor diffs", ["The HTML file on disk", "The browser DOM itself", "A list of CSS classes"], "Blazor builds the tree, compares it with the previous one and sends only the differences to the DOM.", 1),
            ("When does OnParametersSet run?", "After parameters are set, including on every parent re-render", ["Only once at startup", "Before the first render only", "When the user clicks"], "The lifecycle hook is the place for work that depends on the current parameter values.", 2),
            ("What is EditorRequired used for?", "To warn at compile time when a parameter is not supplied", ["To validate user input at runtime", "To make the parameter optional", "To bind the parameter to a form"], "It is a compiler hint for required parameters in markup, not a runtime validation rule.", 3),
            ("Why must a background thread use InvokeAsync?", "Rendering must happen on the renderer's dispatcher thread", ["It makes the call synchronous", "It bypasses the diff", "It avoids re-rendering"], "Touching component state from another thread races with rendering; InvokeAsync marshals the call.", 0),
        ],
    },
    {
        "title": "Hosting and shared state",
        "description": "Choose Server or WebAssembly, share values with cascading parameters and call JavaScript.",
        "reading": [
            "Blazor Server keeps the component tree on the server and talks to the browser over a SignalR circuit. Blazor WebAssembly downloads the runtime and the app, then runs entirely in the browser.",
            "CascadingValue passes an object down the tree without threading it through every component, and IJSRuntime is the bridge to browser APIs that .NET does not expose.",
        ],
        "why": "The hosting model decides latency, offline behaviour and where secrets live, and shared state decides whether two components agree. Picking these two deliberately is most of the architecture of a Blazor app.",
        "use_cases": [
            ("Internal dashboards", "Server hosting with a small circuit is enough and keeps data on the server."),
            ("Offline-capable clients", "WebAssembly keeps working when the connection drops."),
        ],
        "sections": [
            (
                "A cascading value",
                "The provider wraps a subtree; any descendant reads it with a typed cascading parameter.",
                '''<CascadingValue Value="theme">
    <Router AppAssembly="typeof(Program).Assembly" />
</CascadingValue>

@code {
    [CascadingParameter] public Theme Theme { get; set; } = default!;
}''',
                "Every descendant reads the same Theme instance without an explicit parameter chain",
            ),
            (
                "Calling a browser API",
                "InvokeVoidAsync reaches a global function; the runtime is injected.",
                '''@inject IJSRuntime JS

<button @onclick="Scroll">Top</button>

@code {
    private ValueTask Scroll() =>
        JS.InvokeVoidAsync("window.scrollTo", 0, 0);
}''',
                "Clicking the button scrolls the page to the top",
            ),
        ],
        "mistakes": [
            (
                "Storing secrets in a WebAssembly app",
                "The assembly and its configuration are downloaded to the browser, so any key in them is public.",
                "Keep secrets on a server API and call it from the client.",
            ),
            (
                "Treating a cascading value as a notification channel",
                "It is a reference, not a subscription; a mutation may not re-render dependants.",
                "Expose an event or use a state container that calls StateHasChanged on subscribers.",
            ),
        ],
        "challenge": (
            "Where does the code run?",
            "A component calls File.ReadAllText(\"C:/logs/app.log\"). It works on Server and throws on WebAssembly. Why?",
            "One model has the .NET runtime on the server.",
            "WebAssembly runs in the browser sandbox with no filesystem; that call needs a server API or the File System Access API.",
        ),
        "key_points": [
            "Server keeps state on the server over a circuit.",
            "WebAssembly runs the app in the browser.",
            "CascadingValue avoids parameter chains.",
            "IJSRuntime bridges to browser APIs.",
            "Never ship secrets to a WebAssembly client.",
        ],
        "questions": [
            ("Where does a Blazor Server component execute?", "On the server, sending DOM updates over SignalR", ["In the browser with WebAssembly", "In a service worker", "In the database"], "The circuit keeps component state server-side and only UI diffs travel to the browser.", 0),
            ("What is a consequence of WebAssembly hosting?", "The app can run offline once loaded", ["Every click needs a server round trip", "State lives in the server circuit", "JavaScript is not needed at all"], "The runtime and app are in the browser, so rendering and logic continue without a connection.", 1),
            ("What does CascadingValue solve?", "Passing a value down the tree without threading it through every component", ["Caching the render tree", "Sharing state between browsers", "Replacing dependency injection"], "The provider makes the value available to every descendant, which suits themes, auth state and options.", 2),
            ("Why is a secret in a WebAssembly app unsafe?", "The client downloads and can inspect the assembly", ["WebAssembly cannot hold strings", "The browser blocks environment variables", "It is compressed"], "Anything shipped to the client is readable, so secrets belong on a server the client calls.", 3),
            ("What does IJSRuntime.InvokeVoidAsync do?", "Calls a JavaScript function and ignores the return value", ["Executes C# in the browser", "Renders a component", "Opens a WebSocket"], "It is the interop bridge for browser APIs such as scroll, storage or a chart library.", 1),
            ("Which render mode runs a component on the server but streams updates interactively?", "InteractiveServer", ["Static SSR", "InteractiveWebAssembly", "InteractiveAuto on first load"], "InteractiveServer keeps the component on the server and updates the DOM over the circuit.", 2),
            ("Why does a mutable cascaded object not always update the UI?", "A mutation is not a render trigger", ["Cascading values are immutable", "The provider unsubscribes", "Objects cannot be cascaded"], "The tree re-renders when a component decides to; mutations need a notification that leads to StateHasChanged.", 3),
            ("What happens when a Blazor Server circuit is lost?", "The session state is gone and the user must reload", ["The app continues offline", "State moves to WebAssembly", "The server restarts"], "The circuit holds the component state; without it the page has to reconnect and rebuild.", 0),
        ],
    },
    {
        "title": "Data binding and events",
        "description": "Bind inputs with @bind, handle events and keep the value and the UI in agreement.",
        "reading": [
            "@bind sets up two-way binding: the value attribute comes from the field and the change event writes back. @bind:event lets you choose when, such as on input instead of change.",
            "Event handlers are delegates in @onclick, @onchange and friends. For child components, an EventCallback parameter lets the child notify the parent without knowing it.",
        ],
        "why": "Most Blazor bugs in real pages are a binding that writes at the wrong moment or an event that never reaches the parent. Both are one attribute away from correct.",
        "use_cases": [
            ("Live search", "@bind:event=\"oninput\" filters as the user types instead of on blur."),
            ("Child notifications", "A modal exposes OnClose and the parent reacts without a reference to the child."),
        ],
        "sections": [
            (
                "Two-way binding with a chosen event",
                "The default is onchange; oninput updates on every keystroke.",
                '''<input @bind="query" @bind:event="oninput" placeholder="Search" />
<p>@results.Count matches for @query</p>

@code {
    private string query = "";
    private List<Item> results = new();
}''',
                "Typing \"ab\" updates the paragraph without leaving the field",
            ),
            (
                "An EventCallback from child to parent",
                "The child invokes it; the parent subscribes with a method or a lambda.",
                '''@* Confirm.razor *@
<button @onclick="() => OnConfirm.InvokeAsync(true)">Yes</button>

@code {
    [Parameter] public EventCallback<bool> OnConfirm { get; set; }
}''',
                "<Confirm OnConfirm=\"Handle\" /> calls Handle(true) on click",
            ),
        ],
        "mistakes": [
            (
                "Binding to a property without a setter",
                "The generated assignment fails to compile, or the value never comes back from the input.",
                "Bind to a field or to a property with both get and set.",
            ),
            (
                "Using Action instead of EventCallback for a child event",
                "The parent is not re-rendered after the callback, so the UI lags behind the state.",
                "Declare the parameter as EventCallback<T> so the renderer is notified.",
            ),
        ],
        "challenge": (
            "Why does the list not filter while typing?",
            "An <input @bind=\"query\" /> filters on every change, but the list only updates when focus leaves the field. What is the one-attribute fix?",
            "The default binding event is change.",
            "Add @bind:event=\"oninput\" so the field writes back on each keystroke.",
        ),
        "key_points": [
            "@bind is two-way: value in, change event out.",
            "@bind:event chooses the triggering event.",
            "@bind:after runs code after the value is set.",
            "EventCallback notifies the parent and schedules a render.",
            "Handlers are delegates, so lambdas work inline.",
        ],
        "questions": [
            ("Which event does @bind use by default?", "change", ["input", "keydown", "click"], "The default waits for change, which for a text input means losing focus or pressing Enter.", 0),
            ("How do you update on every keystroke?", "@bind:event=\"oninput\"", ["@bind:onchange=\"false\"", "@onchange=\"bind\"", "@bind:immediate"], "oninput fires on each edit, so the bound value and any dependent UI follow the typing.", 1),
            ("What does EventCallback give the parent?", "A delegate the child invokes that also triggers a re-render", ["A direct reference to the child", "A static event", "A two-way binding"], "The renderer wraps the callback so the parent re-renders after the child's event completes.", 2),
            ("Why can you not bind to a read-only property?", "Binding writes the value back through a setter", ["Read-only properties cannot be serialised", "The compiler requires a field", "It breaks change detection"], "Two-way binding assigns to the member, so a missing setter makes the second direction impossible.", 3),
            ("What does @bind:after do?", "Runs an expression after the bound value is assigned", ["Reverses the binding", "Runs before the value is set", "Disables the binding"], "It is the place to trigger a search or a save once the new value is already in the field.", 1),
            ("What is the difference between @onclick and @onclick:preventDefault?", "The second also prevents the browser default action", ["The second is async", "The first does not fire", "The first needs a parameter"], "Modifiers such as preventDefault and stopPropagation configure the event listener, not the handler.", 2),
            ("How does a child component expose a value to the parent?", "An EventCallback parameter invoked with the value", ["A public field the parent reads", "A static property", "A CSS class"], "The callback is the supported direction of communication; reading the child's internals couples the two.", 3),
            ("Why prefer @bind over a manual value plus onchange?", "The two directions stay in one declaration", ["It is faster at runtime", "It works without a handler", "It bypasses validation"], "One attribute keeps the value and the UI in sync, which is easier to read and harder to get wrong.", 0),
        ],
    },
    {
        "title": "Routing and layouts",
        "description": "Map URLs to components, read parameters from the address and share the shell with layouts.",
        "reading": [
            "@page at the top of a component registers a route. Route parameters match by name, can carry a type constraint such as {Id:int}, and are bound to parameters of the component.",
            "The Router component in App.razor decides which component renders for the address. Layouts wrap a page with @layout, and NavLink highlights the active route, which is how a navigation shell is built.",
        ],
        "why": "Routing is the contract users type into the address bar. A wrong constraint or a page that ignores query values turns a bookmark into a 404 or a screen that cannot be shared.",
        "use_cases": [
            ("Detail pages", "/items/{Id:int} renders one item and can be bookmarked."),
            ("Filtered lists", "The page reads ?page=2 from the query so the URL reflects the view."),
        ],
        "sections": [
            (
                "A constrained route",
                "The parameter arrives as an int because the constraint matched.",
                '''@page "/items/{Id:int}"
@inject IItemService Items

<h1>@item?.Name</h1>

@code {
    [Parameter] public int Id { get; set; }
    private Item? item;

    protected override async Task OnParametersSetAsync()
        => item = await Items.FindAsync(Id);
}''',
                "GET /items/7 -> the detail page for item 7\nGET /items/abc -> NotFound page",
            ),
            (
                "Reading the query string",
                "Values that are not part of the path are supplied explicitly.",
                '''@page "/items"
@inject NavigationManager Nav

@code {
    [SupplyParameterFromQuery] public int? Page { get; set; }

    private void Next() =>
        Nav.NavigateTo($"/items?page={(Page ?? 1) + 1}");
}''',
                "/items?page=2 -> Page is 2 and the Next button goes to page 3",
            ),
        ],
        "mistakes": [
            (
                "Reusing the same component instance without handling parameter changes",
                "Navigating from /items/7 to /items/8 may not recreate the component, so stale data stays on screen.",
                "Load data in OnParametersSetAsync instead of only in OnInitializedAsync.",
            ),
            (
                "Putting navigation state only in fields",
                "A refresh or a shared link loses the filter, which surprises users and support.",
                "Reflect the state in the URL and read it back as a parameter.",
            ),
        ],
        "challenge": (
            "Why does the detail page show the old item?",
            "Clicking from item 7 to item 8 changes the address but the screen still shows item 7, and the data loads in OnInitializedAsync. Why?",
            "The component may be reused rather than recreated.",
            "Move the load to OnParametersSetAsync, which runs whenever the route parameter changes.",
        ),
        "key_points": [
            "@page registers a route for a component.",
            "Route constraints such as {Id:int} gate the match.",
            "SupplyParameterFromQuery reads the query string.",
            "OnParametersSetAsync reloads when the address changes.",
            "Layouts and NavLink build the navigation shell.",
        ],
        "questions": [
            ("What does @page \"/items/{Id:int}\" do?", "Registers the route and binds Id as an int", ["Creates a controller action", "Adds a query parameter", "Sets the layout"], "The directive registers the route with a constraint, and the segment is bound to the matching parameter.", 0),
            ("What happens when a route constraint does not match?", "No route matches and the NotFound content renders", ["The parameter becomes zero", "The page throws", "The value is read from the query"], "Constraints are part of matching, so /items/abc simply does not route to the int rule.", 1),
            ("How is a query string value read into a component?", "[SupplyParameterFromQuery] on a property", ["A parameter with the same name as the path", "[RouteParameter] on the property", "Reading the DOM"], "Query values are not part of the path template, so they are supplied explicitly from the query.", 2),
            ("Which lifecycle method runs again when only the route parameter changes?", "OnParametersSetAsync", ["OnInitializedAsync", "DisposeAsync", "OnAfterRenderAsync only"], "The component instance can be reused, so initialization runs once while parameter setting runs on every navigation to it.", 3),
            ("What does @layout specify?", "The layout component that wraps the page", ["The CSS file to load", "The routing assembly", "The parent component"], "The layout provides the shell, and @layout selects an alternative to the default.", 1),
            ("What is NavLink for?", "A link that marks itself active for the current route", ["A button that navigates in code", "A form submit control", "An anchor with caching"], "NavLink compares the current URI with its href and applies an active class, which is how menus highlight.", 2),
            ("Why keep filters in the URL?", "The view can be bookmarked, shared and restored on refresh", ["It makes the query faster", "It avoids re-rendering", "It removes the need for parameters"], "The URL is the state users can copy; fields alone disappear on reload.", 3),
            ("Where is the Router component usually declared?", "In App.razor, around the layout and page", ["In every page component", "In Program.cs only", "In the CSS bundle"], "App.razor is the root shell, so the Router and its NotFound content live there.", 0),
        ],
    },
    {
        "title": "Forms and validation",
        "description": "Edit a model with EditForm, show field errors and submit only when the data is valid.",
        "reading": [
            "EditForm wraps a model in an EditContext. OnValidSubmit fires only when the validators find no error, and the input components bind to properties of the model.",
            "DataAnnotationsValidator plugs the [Required] and [Range] attributes into the form, while ValidationMessage shows the error next to the field and ValidationSummary collects them all.",
        ],
        "why": "A form is where user input meets persistence. Validating on the client for feedback and on the server for truth is the pattern, and Blazor gives the first half almost for free.",
        "use_cases": [
            ("Settings page", "A model with required fields and range limits that saves only when valid."),
            ("Server-side re-check", "The same annotations are re-evaluated in the API, so a crafted request is still rejected."),
        ],
        "sections": [
            (
                "A validated form",
                "InputText binds the property; the validator and the messages do the rest.",
                '''<EditForm Model="model" OnValidSubmit="Save">
    <DataAnnotationsValidator />
    <ValidationSummary />

    <InputText @bind-Value="model.Name" />
    <ValidationMessage For="() => model.Name" />

    <InputNumber @bind-Value="model.Price" />
    <button type="submit">Save</button>
</EditForm>

@code {
    private ItemModel model = new();

    private async Task Save() => await Repo.SaveAsync(model);
}''',
                "Empty name -> the submit is blocked and the message appears\nValid input -> Save runs",
            ),
            (
                "Custom validation",
                "The context exposes the model and the messages; the callback runs on each change.",
                '''private ValidationResult? Check(EditContext ctx)
{
    var m = (ItemModel)ctx.Model;
    return m.Price <= 0
        ? new ValidationResult("Price must be positive", new[] { nameof(m.Price) })
        : ValidationResult.Success;
}

// in OnInitialized
var store = new ValidationMessageStore(editContext);
editContext.OnFieldChanged += (_, e) => store.Add(...);''',
                "A price of 0 shows the custom message under the field",
            ),
        ],
        "mistakes": [
            (
                "Validating only in the browser",
                "The annotations are in the component, so any direct API call skips them.",
                "Repeat the validation in the server endpoint, which is the only place that can be trusted.",
            ),
            (
                "Using <form> instead of <EditForm>",
                "No context, no validation and no valid-submit event, and the page reloads.",
                "Use EditForm so Blazor owns the submit and the validation cycle.",
            ),
        ],
        "challenge": (
            "Why does the submit go through with an empty name?",
            "The model has [Required] on Name, but OnValidSubmit fires with an empty field. What is missing from the form?",
            "The attributes exist; nothing evaluates them.",
            "<DataAnnotationsValidator /> inside the EditForm, which connects the annotations to the EditContext.",
        ),
        "key_points": [
            "EditForm owns the submit and the validation cycle.",
            "OnValidSubmit only runs when validation passes.",
            "DataAnnotationsValidator enables the attributes.",
            "ValidationMessage shows the error per field.",
            "Server-side validation is still mandatory.",
        ],
        "questions": [
            ("When does OnValidSubmit run?", "Only when the validators report no errors", ["On every submit", "On every keystroke", "Only after OnInvalidSubmit"], "The form validates first; an invalid submit goes to OnInvalidSubmit instead.", 0),
            ("What connects [Required] to the form?", "The DataAnnotationsValidator component", ["The ValidationSummary component", "The InputText component", "The @page directive"], "It reads the annotations through the EditContext and registers them as validators for the fields.", 1),
            ("What does ValidationMessage For=\"() => model.Name\" do?", "Shows the errors of that field", ["Validates the whole model", "Binds the field", "Clears the errors"], "The expression identifies the field, so the message appears next to the input that caused it.", 2),
            ("Why is client validation not enough?", "A crafted request can bypass the UI and reach the API", ["Browsers disable validation in production", "The attributes are removed at build time", "Blazor cannot read annotations"], "The server is the only enforcement point; the client copy exists for feedback, not security.", 3),
            ("Which component displays all the errors at once?", "ValidationSummary", ["ValidationMessage", "EditForm", "InputText"], "The summary collects the messages, usually at the top of the form, while ValidationMessage is per field.", 1),
            ("What does InputNumber bind?", "A numeric property with the right parsing", ["A string always", "A date", "A checkbox"], "Typed input components parse and format the value so the model keeps its type.", 2),
            ("What happens when a plain <form> is submitted?", "The browser posts and the page reloads", ["Blazor validates the model", "OnValidSubmit fires", "The app keeps the state"], "Without EditForm the submit is a normal browser navigation, which discards the circuit state.", 3),
            ("Where do custom validation messages get registered?", "In a ValidationMessageStore created from the EditContext", ["In the CSS bundle", "In the model attributes only", "In Program.cs"], "The store holds messages tied to fields, and the form displays them during the validation cycle.", 0),
        ],
    },
]
