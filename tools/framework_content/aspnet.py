"""Conteudo do track ASP.NET Core (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Minimal APIs and dependency injection",
        "description": "Map a route to a lambda, let the container supply the arguments and return a typed result.",
        "reading": [
            "A minimal API is a MapGet or MapPost call on the app. The lambda parameters are bound from the route, the query string, the body or the service container, and the return value becomes the HTTP response.",
            "The built-in container registers services with a lifetime: singleton for one instance, scoped for one request and transient for every resolution. Injecting through parameters keeps handlers testable and avoids static state.",
        ],
        "why": "Minimal APIs remove the controller ceremony without removing the pieces that matter: model binding, status codes and dependency injection still decide whether the endpoint is correct.",
        "use_cases": [
            ("Small services", "A handful of JSON endpoints with no controllers and no ceremony."),
            ("Backend for a SPA", "Routes return Results.Json and the container supplies the repository."),
        ],
        "sections": [
            (
                "A route with an injected service",
                "The route template binds id; the repository comes from the container because it is registered.",
                '''builder.Services.AddScoped<IItemRepository, ItemRepository>();
var app = builder.Build();

app.MapGet("/items/{id:int}", async (int id, IItemRepository repo) =>
{
    var item = await repo.FindAsync(id);
    return item is null ? Results.NotFound() : Results.Ok(item);
});''',
                "GET /items/7  ->  200 {\"id\":7,\"name\":\"x\"}\nGET /items/99 ->  404",
            ),
            (
                "Created and validation",
                "Results.Created carries the Location; Results.ValidationProblem returns the 400 with field errors.",
                '''app.MapPost("/items", async (Item item, IItemRepository repo) =>
{
    if (string.IsNullOrWhiteSpace(item.Name))
        return Results.ValidationProblem(new Dictionary<string, string[]>
        {
            ["name"] = ["Name is required"]
        });

    var created = await repo.AddAsync(item);
    return Results.Created($"/items/{created.Id}", created);
});''',
                "POST {\"name\":\"\"} -> 400 {\"errors\":{\"name\":[\"Name is required\"]}}\nPOST {\"name\":\"x\"}  -> 201 Location: /items/8",
            ),
        ],
        "mistakes": [
            (
                "Registering a repository as a singleton when it holds a DbContext",
                "A DbContext is not thread-safe and its tracked entities leak between requests.",
                "Register the context and the repository as scoped, one per request.",
            ),
            (
                "Returning a raw string for every outcome",
                "The client cannot tell success from failure and the OpenAPI document loses the response types.",
                "Return Results.Ok, Results.NotFound or Results.Created so the status and type are explicit.",
            ),
        ],
        "challenge": (
            "Where does the page value come from?",
            "MapGet(\"/items\", (int page, IItemRepository repo) => ...) is called as /items?page=2. How is page bound?",
            "There is no route token named page.",
            "From the query string: simple parameters without a route token are bound from the query, and a missing value fails the request.",
        ),
        "key_points": [
            "MapGet and MapPost declare endpoints on the app.",
            "Lambda parameters bind from route, query, body and DI.",
            "Scoped services live for one request.",
            "Results.* sets the status code explicitly.",
            "A DbContext must never be a singleton.",
        ],
        "questions": [
            ("How does a minimal API handler receive a registered service?", "As a parameter typed with the service interface", ["Through a static locator", "By new-ing it inside the lambda", "From appsettings.json"], "Parameters whose type is registered in the container are resolved by DI; route and query values fill the rest.", 0),
            ("What lifetime gives one instance per HTTP request?", "Scoped", ["Singleton", "Transient", "Static"], "Scoped services are created at the start of the request and disposed at the end, which matches a DbContext.", 1),
            ("What does Results.Created(\"/items/8\", item) set?", "201 plus a Location header and the body", ["200 with no body", "204 with the Location header", "302 to /items/8"], "Created is 201 with the resource URL and payload, which is the REST answer for a successful POST.", 2),
            ("Why is a singleton repository over a DbContext wrong?", "A DbContext is not thread-safe and would be shared across requests", ["Singletons are slower to resolve", "The container rejects it at startup", "It prevents migrations"], "Sharing the context across concurrent requests corrupts the change tracker and connection state.", 3),
            ("Where is an int parameter bound when the route has no matching token?", "From the query string", ["From the request body as JSON", "From a header named after it", "From the service container"], "Simple types bind from route values first and then from the query string; body binding needs a complex type or [FromBody].", 1),
            ("What does Results.ValidationProblem return?", "A 400 with an errors dictionary", ["A 422 with a stack trace", "A 500 with the exception text", "A 200 with warnings"], "It produces the standard problem details shape for field validation, which clients can map back to the form.", 2),
            ("What is the difference between MapGet and MapPost?", "The HTTP method they match", ["MapPost has no response", "MapGet is for JSON only", "MapPost skips binding"], "Both declare endpoints; the method in the name filters which requests match the route.", 3),
            ("Why keep endpoints small and delegate to services?", "Business rules stay testable without the web pipeline", ["Minimal APIs forbid large lambdas", "The compiler rejects long methods", "Services are required for routing"], "A service can be unit-tested directly, and the endpoint stays a thin translation of HTTP to a call.", 0),
        ],
    },
    {
        "title": "EF Core and middleware",
        "description": "Query with LINQ, save with the change tracker and understand the order of the pipeline.",
        "reading": [
            "EF Core maps classes to tables through a DbContext. LINQ queries are translated to SQL, the change tracker notices modifications and SaveChangesAsync writes them inside a transaction.",
            "Middleware is a chain of functions around the request: each one can short-circuit or call next. The order of UseRouting, UseAuthentication, UseAuthorization and the endpoint mapping is not decorative.",
        ],
        "why": "Two of the most common production bugs in ASP.NET Core are a query that fetches the whole table and a middleware registered in the wrong order. Both are cheap to avoid once the model is clear.",
        "use_cases": [
            ("CRUD API", "DbContext plus LINQ covers most endpoints without handwritten SQL."),
            ("Cross-cutting concerns", "Middleware logs, times or adds headers for every request."),
        ],
        "sections": [
            (
                "A filtered projection",
                "Only the needed columns travel and AsNoTracking avoids the cost of tracking read-only data.",
                '''var page = await db.Items
    .Where(i => i.Price > 10)
    .OrderBy(i => i.Name)
    .Skip((pageNumber - 1) * 20)
    .Take(20)
    .Select(i => new ItemDto(i.Id, i.Name, i.Price))
    .AsNoTracking()
    .ToListAsync();''',
                "SELECT i.Id, i.Name, i.Price FROM Items i\nWHERE i.Price > 10 ORDER BY i.Name OFFSET 0 ROWS FETCH NEXT 20 ROWS ONLY",
            ),
            (
                "A logging middleware",
                "The middleware runs before the endpoint and sees the status after the next call returns.",
                '''app.Use(async (context, next) =>
{
    var sw = Stopwatch.StartNew();
    await next();
    logger.LogInformation("{Path} {Status} {Ms}ms",
        context.Request.Path, context.Response.StatusCode, sw.ElapsedMilliseconds);
});''',
                "GET /items 200 12ms",
            ),
        ],
        "mistakes": [
            (
                "Calling ToList() before filtering",
                "The whole table is materialised in memory and the filter runs in C#, which hides the cost until production.",
                "Keep IQueryable until the end and let the provider translate Where, OrderBy and Skip.",
            ),
            (
                "Putting UseAuthorization before UseAuthentication",
                "The user is not populated when authorization runs, so every protected route returns 401.",
                "Register UseAuthentication first, then UseAuthorization, and map endpoints last.",
            ),
        ],
        "challenge": (
            "Why did a page become slow?",
            "An endpoint that used to take 20 ms now takes 2 s. It calls db.Items.ToListAsync() and then filters with a foreach. What is the fix?",
            "Look at where the filtering happens.",
            "Move the filter into the LINQ query before materialising, so SQL does the work and only the matching rows cross the wire.",
        ),
        "key_points": [
            "LINQ on DbSet is translated to SQL.",
            "Filter before ToList, never after.",
            "AsNoTracking suits read-only queries.",
            "SaveChangesAsync wraps the changes in a transaction.",
            "Middleware order decides what each layer sees.",
        ],
        "questions": [
            ("When does EF Core send the SQL to the database?", "When the query is enumerated or materialised", ["When the query variable is declared", "When the context is created", "When the app starts"], "LINQ builds an expression tree; the command runs on ToList, FirstOrDefault or an async equivalent.", 0),
            ("What does AsNoTracking change?", "Entities are not tracked, which is cheaper for read-only data", ["The query skips the database", "Writes are disabled forever", "The connection stays open"], "No change tracking means less memory and no identity resolution, so use it when you will not update the rows.", 1),
            ("Why is ToList() before Where a problem?", "Every row is fetched and the filter runs in memory", ["ToList is not allowed on DbSet", "It breaks the transaction", "It disables migrations"], "The database cannot apply a filter that happens after materialisation, so the transfer and memory cost grow with the table.", 2),
            ("Which middleware must run before UseAuthorization?", "UseAuthentication", ["UseStaticFiles", "UseHttpsRedirection", "MapControllers"], "Authorization reads the user built by authentication; without it, HttpContext.User is anonymous and protected routes fail.", 3),
            ("What does SaveChangesAsync do with multiple changes?", "Writes them in a single transaction", ["Writes each row in its own transaction", "Writes only the first change", "Queues them for later"], "The context batches the detected changes and commits them together, rolling back if one fails.", 1),
            ("Why select into a DTO instead of returning the entity?", "Only the needed columns are read and the API shape is decoupled from the table", ["DTOs are required by EF Core", "Entities cannot be serialised", "It disables the change tracker"], "A projection reduces the payload and keeps navigation properties and internal columns out of the JSON.", 2),
            ("What does Skip((page - 1) * 20).Take(20) produce?", "A paged query with an offset and a limit", ["A random sample", "A cached page", "A full table scan only"], "Skip and Take translate to OFFSET and FETCH (or LIMIT), which is how paging is done in SQL.", 3),
            ("What happens if a middleware never calls next()?", "The request ends there with whatever response it produced", ["The pipeline restarts", "The endpoint runs twice", "The server throws"], "Short-circuiting is legitimate for auth or caching, but a middleware that forgets next() answers every request itself.", 0),
        ],
    },
    {
        "title": "Configuration, options and environments",
        "description": "Layer appsettings, environment variables and user secrets into typed options.",
        "reading": [
            "IConfiguration is a stack of providers: appsettings.json, appsettings.{Environment}.json, environment variables and command line, with the last one winning. The environment name comes from ASPNETCORE_ENVIRONMENT.",
            "The options pattern binds a section to a class and validates it at startup. That turns a typo in a JSON key into a failed boot instead of a null at runtime.",
        ],
        "why": "Configuration is where environments differ, and a missing key that only fails on the third request is one of the most expensive bugs to diagnose. Typed, validated options move that failure to startup.",
        "use_cases": [
            ("Per-environment settings", "Development uses localhost and Production reads the connection string from the environment."),
            ("Feature flags", "A section turns a feature on per deployment without a new build."),
        ],
        "sections": [
            (
                "Binding and validating options",
                "The binding happens once; validation runs when the app starts.",
                '''builder.Services.AddOptions<MailOptions>()
    .Bind(builder.Configuration.GetSection("Mail"))
    .Validate(o => !string.IsNullOrWhiteSpace(o.Host),
        "Mail:Host is required")
    .ValidateOnStart();''',
                "Missing Mail:Host -> the app fails at startup with the message",
            ),
            (
                "Reading a value by environment",
                "appsettings.Development.json overrides the base file only in Development.",
                '''// appsettings.json
{ "Mail": { "Host": "smtp.prod.example" } }
// appsettings.Development.json
{ "Mail": { "Host": "localhost" } }''',
                "ASPNETCORE_ENVIRONMENT=Development -> Host=localhost",
            ),
        ],
        "mistakes": [
            (
                "Committing secrets to appsettings.json",
                "The repository becomes the leak, and rotation means rewriting history.",
                "Use user secrets in development and the environment or a vault in production.",
            ),
            (
                "Reading configuration with magic strings in every class",
                "A renamed key compiles and fails at runtime, in one code path only.",
                "Bind to a typed options class and inject IOptions<T>.",
            ),
        ],
        "challenge": (
            "Which value wins?",
            "appsettings.json sets Mail:Host to smtp.prod, appsettings.Development.json sets localhost, and the environment variable Mail__Host is set to sandbox. Which is used in Development?",
            "Providers are added in order and the last one wins.",
            "sandbox - environment variables are added after the JSON providers, and __ maps to the colon separator.",
        ),
        "key_points": [
            "Configuration is a layered set of providers.",
            "The last provider wins.",
            "ASPNETCORE_ENVIRONMENT picks the environment file.",
            "The options pattern binds a section to a class.",
            "ValidateOnStart turns bad config into a boot failure.",
        ],
        "questions": [
            ("Which provider has the highest priority by default?", "Environment variables added after the JSON files", ["appsettings.json", "appsettings.Development.json", "The defaults hard-coded in code"], "Providers are appended, so the last one wins; environment variables come after the JSON files.", 0),
            ("How does an environment variable name a nested key?", "Mail__Host, with a double underscore", ["Mail.Host in the name", "MAIL_HOST with one underscore", "Mail:Host in the name"], "The double underscore is the separator that maps to the colon in the configuration key.", 1),
            ("What does ValidateOnStart do?", "Fails the app at startup when the options are invalid", ["Validates each request", "Skips binding", "Reloads the file on change"], "It runs the validation delegates during startup, so a bad key stops the deploy instead of a later request.", 2),
            ("Where should a database password live in development?", "User secrets outside the repository", ["appsettings.Development.json committed", "A constant in the DbContext", "The launchSettings.json file committed"], "User secrets live in the developer profile, so the value never enters source control.", 3),
            ("What does IOptions<T> give a class?", "A strongly typed snapshot of its configuration section", ["A live database connection", "A logger instance", "A routing table"], "The binding happens once, and the class reads properties instead of magic string keys.", 1),
            ("Which environment name does ASP.NET Core treat specially?", "Development, which enables the developer exception page", ["Local, which enables HTTPS", "Test, which disables logging", "Debug, which enables hot reload"], "The hosting environment drives which JSON file loads and whether developer-only middleware runs.", 2),
            ("Why is a hard-coded connection string in code a problem?", "It cannot differ per environment without a rebuild", ["It is slower than configuration", "It breaks migrations", "It disables pooling"], "Different environments need different values; configuration keeps the build identical everywhere.", 3),
            ("What is the cheapest way to prove configuration is correct?", "Fail at startup with a clear message", ["Log a warning on each request", "Add a null check in every class", "Document the keys in the README"], "A startup failure is immediate and unambiguous, while a null at runtime can surface hours later in one code path.", 0),
        ],
    },
    {
        "title": "Authentication and authorization",
        "description": "Verify who the caller is, then decide what they may do - and keep 401 and 403 apart.",
        "reading": [
            "Authentication answers who the caller is; authorization answers what they may do. AddAuthentication registers the schemes and UseAuthentication builds HttpContext.User from the token or cookie.",
            "Policies combine requirements over claims and roles. RequireAuthorization applies them to minimal API endpoints, and [Authorize] does the same for controllers, with an optional policy name.",
        ],
        "why": "Protecting an endpoint is a two-part decision that is easy to half-do: a route with authentication but no authorization happily serves anonymous callers, and that mistake has shipped in real products.",
        "use_cases": [
            ("JWT APIs", "A bearer token carries the user id and scopes, checked on every request."),
            ("Role-gated admin", "A policy requires the admin claim for the administration routes."),
        ],
        "sections": [
            (
                "A policy over a claim",
                "The policy is named once and reused on every endpoint that needs it.",
                '''builder.Services.AddAuthorization(o =>
    o.AddPolicy("admin", p => p.RequireClaim("role", "admin")));

app.MapGet("/admin/users", () => Results.Ok(users))
   .RequireAuthorization("admin");''',
                "No token      -> 401\nValid, no claim -> 403\nadmin claim   -> 200",
            ),
            (
                "Reading the caller",
                "ClaimsPrincipal exposes the claims the scheme produced.",
                '''app.MapGet("/me", (ClaimsPrincipal user) =>
{
    var id = user.FindFirstValue(ClaimTypes.NameIdentifier);
    return id is null ? Results.Unauthorized() : Results.Ok(new { id });
}).RequireAuthorization();''',
                "GET /me with a bearer token -> 200 {\"id\":\"42\"}",
            ),
        ],
        "mistakes": [
            (
                "Relying on the UI to hide admin links",
                "Hiding a button is not access control; the endpoint is still reachable with curl.",
                "Require a policy on the endpoint itself, not only in the interface.",
            ),
            (
                "Returning 403 when the token is missing",
                "The client cannot tell it needs to log in rather than that it lacks a permission.",
                "Send 401 without valid credentials and 403 only when an authenticated caller is not allowed.",
            ),
        ],
        "challenge": (
            "Which code is right?",
            "An anonymous request hits a protected endpoint; a logged-in user without the admin claim hits the admin one. Which status does each get?",
            "Two different questions: identity and permission.",
            "401 for the anonymous request, 403 for the authenticated user without the claim.",
        ),
        "key_points": [
            "Authentication identifies; authorization decides.",
            "UseAuthentication must run before UseAuthorization.",
            "Policies combine claims and roles into a named rule.",
            "RequireAuthorization and [Authorize] apply the policy.",
            "401 means no valid identity; 403 means not allowed.",
        ],
        "questions": [
            ("What does a 401 response mean?", "No valid credentials were presented", ["The caller is authenticated but not allowed", "The route does not exist", "The token expired and was renewed"], "401 is about identity: the request lacks a valid token or cookie, so the client should authenticate.", 0),
            ("What does a 403 response mean?", "The caller is authenticated but lacks permission", ["The caller sent no token", "The server crashed", "The route requires HTTPS"], "Authorization ran and denied: the identity is known, the policy failed.", 1),
            ("Which call registers a named policy?", "AddAuthorization with AddPolicy", ["AddAuthentication with AddScheme", "UseRouting", "MapControllers"], "AddPolicy defines the name and requirements, which endpoints then reference by name.", 2),
            ("Why is hiding an admin link insufficient?", "The endpoint is still callable directly", ["Links are cached by the browser", "Razor cannot hide links", "It breaks the layout"], "Only a server-side check protects the data; the UI is a convenience, not a control.", 3),
            ("What does RequireAuthorization(\"admin\") do on a minimal API route?", "Applies the named policy to that endpoint", ["Adds the route to the admin area", "Requires the admin role in the UI", "Skips authentication"], "It attaches the policy as endpoint metadata, which the authorization middleware evaluates per request.", 1),
            ("Where does HttpContext.User come from?", "The authentication scheme selected for the request", ["A header the controller sets", "The session cookie always", "The route parameters"], "UseAuthentication runs the scheme, which validates the token and builds the ClaimsPrincipal.", 2),
            ("What happens if UseAuthorization runs before UseAuthentication?", "Protected routes fail because the user is still anonymous", ["The app refuses to start", "The token is validated twice", "Authorization is skipped"], "Order matters: authorization reads the principal that authentication has not yet produced.", 3),
            ("Which claim type commonly holds the user id in a JWT?", "The sub claim, mapped to NameIdentifier by default", ["The role claim", "The iss claim", "The exp claim"], "sub identifies the subject; the JWT handler maps it to ClaimTypes.NameIdentifier unless mapping is disabled.", 0),
        ],
    },
    {
        "title": "Testing with WebApplicationFactory",
        "description": "Boot the real pipeline in memory, swap the database and assert status and JSON.",
        "reading": [
            "WebApplicationFactory<Program> starts the app in memory with TestServer, so requests go through routing, DI and middleware without a port. Program must be reachable, which in minimal hosting means a public partial class Program declaration.",
            "The factory exposes WithWebHostBuilder, where services are replaced: the DbContext points at an in-memory or containerised database, and external clients become fakes.",
        ],
        "why": "Integration tests prove the wiring that unit tests skip: model binding, filters, middleware order and serialisation. In ASP.NET Core that layer is cheap to test, so there is no excuse for shipping it unverified.",
        "use_cases": [
            ("Endpoint contracts", "Assert that POST returns 201 with a Location and that a bad body returns 400."),
            ("Authorization", "Send a request with and without a token and check 401 and 200."),
        ],
        "sections": [
            (
                "A test against the real pipeline",
                "The client is the same HttpClient the front end would use.",
                '''public class ItemsTests : IClassFixture<WebApplicationFactory<Program>>
{
    private readonly HttpClient _client;

    public ItemsTests(WebApplicationFactory<Program> factory)
        => _client = factory.CreateClient();

    [Fact]
    public async Task Missing_item_returns_404()
    {
        var response = await _client.GetAsync("/items/999");
        Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
    }
}''',
                "Passed! - Failed: 0, Passed: 1",
            ),
            (
                "Swapping the database",
                "The test host replaces the registration, so the app talks to an isolated store.",
                '''var factory = new WebApplicationFactory<Program>()
    .WithWebHostBuilder(b => b.ConfigureServices(services =>
    {
        services.RemoveAll<DbContextOptions<AppDb>>();
        services.AddDbContext<AppDb>(o => o.UseInMemoryDatabase("tests"));
    }));''',
                "The same endpoint now reads the in-memory database",
            ),
        ],
        "mistakes": [
            (
                "Testing only the service layer",
                "Binding, status codes and middleware order stay unverified, which is where most regressions live.",
                "Add a handful of integration tests per controller or endpoint group.",
            ),
            (
                "Sharing one database between tests",
                "Test order changes the data and the suite becomes flaky.",
                "Create a fresh database per test class, or reset it in the fixture.",
            ),
        ],
        "challenge": (
            "Why does WebApplicationFactory<Program> not compile?",
            "The factory cannot find the Program type after adding the test project. What is missing?",
            "Top-level statements hide the generated class.",
            "Add `public partial class Program { }` at the end of Program.cs so the test project can reference it.",
        ),
        "key_points": [
            "WebApplicationFactory runs the app in memory.",
            "Program must be public and partial for the factory.",
            "WithWebHostBuilder replaces services for the test.",
            "The HttpClient goes through the real middleware.",
            "Fresh data per test keeps the suite deterministic.",
        ],
        "questions": [
            ("What does WebApplicationFactory replace?", "The network server, keeping the rest of the pipeline", ["The routing table", "The DI container entirely", "The JSON serialiser"], "It hosts the app on TestServer, so requests skip the socket but keep routing, middleware and DI.", 0),
            ("Why declare `public partial class Program`?", "So the test project can reference the entry point type", ["To enable top-level statements", "To expose the DI container", "To turn on development mode"], "Top-level statements generate an internal Program class; making it public and partial lets the factory use it as a type argument.", 1),
            ("What does WithWebHostBuilder allow?", "Changing services and configuration for one test host", ["Running the app on another port", "Skipping authentication", "Compiling the app twice"], "It gives a builder hook where registrations are replaced before the test host starts.", 2),
            ("What is the main advantage over a unit test of the handler?", "It verifies binding, middleware and status codes together", ["It runs faster", "It needs no assertions", "It avoids the database entirely"], "Unit tests miss the HTTP layer; the integration test proves the request reaches the endpoint and the response is well formed.", 3),
            ("How do you assert a 201 with a Location header?", "Check response.StatusCode and response.Headers.Location", ["Check only the body text", "Read the request URI", "Check the server logs"], "The status and the Location header are the contract of a creation endpoint.", 1),
            ("Why remove the existing DbContextOptions before adding the test one?", "Two providers registered together make the container ambiguous", ["The old one is read-only", "EF Core rejects in-memory by default", "It speeds up startup"], "Removing the production registration leaves exactly one provider, so the app resolves the test database.", 2),
            ("What problem does a shared database cause?", "Tests depend on each other's rows and order", ["The tests run slower", "The client cannot send JSON", "The factory cannot start"], "Shared mutable state makes results order-dependent; isolation is what makes failures meaningful.", 3),
            ("Which request proves authorization works?", "The same route with no token and with a valid one", ["Two requests with the same token", "A request to a public route", "A request with an empty body"], "401 without credentials and 200 with them is the pair that shows the policy is applied.", 0),
        ],
    },
]
