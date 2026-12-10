"""Conteudo do track Laravel (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Routing and controllers",
        "description": "Map a URL to a controller action and read the request data that arrives.",
        "reading": [
            "A route is a mapping between an HTTP verb plus a URI and a controller method. Route::get, Route::post and friends register the rule; the framework matches the incoming request against the map and dispatches to the handler.",
            "Controllers group related actions and receive the request through injected parameters or the Request facade. Route model binding turns a path segment into an Eloquent model automatically, so the action receives a ready object.",
        ],
        "why": "Routing is the front door of the application: a clear, predictable map of URLs to actions keeps the rest of the code organised and makes the API easy to reason about.",
        "use_cases": [
            ("Resource routes", "Route::resource registers the seven standard CRUD actions for a controller in one line."),
            ("Named routes", "Giving a route a name lets you generate its URL with route() instead of hard-coding paths."),
        ],
        "sections": [
            (
                "A controller action with model binding",
                "The {post} segment is resolved to an Eloquent model before the method runs.",
                "Route::get('/posts/{post}', [PostController::class, 'show']);\n\nclass PostController extends Controller\n{\n    public function show(Post $post)\n    {\n        return view('posts.show', compact('post'));\n    }\n}",
                "GET /posts/7 -> renders posts.show with $post loaded from the database",
            ),
            (
                "Reading request input",
                "The Request object exposes query, body and files through a single API.",
                "$title = $request->input('title');\n$tags = $request->input('tags', []);\n$file = $request->file('avatar');\n\nif ($request->isMethod('post')) {\n    // ...\n}",
                "input returns the value or the default; file returns an UploadedFile",
            ),
        ],
        "mistakes": [
            (
                "Putting business logic in the route closure",
                "The closure grows until it is untestable and duplicated across routes.",
                "Move the logic into a controller or a service class and keep the route as a one-liner.",
            ),
            (
                "Forgetting to name routes that are referenced in views",
                "Blade templates and redirects hard-code paths that break when the URI changes.",
                "Name every route and generate URLs with route('posts.show', $post).",
            ),
        ],
        "challenge": (
            "404 or 405?",
            "A route exists for /posts only as Route::post. What does GET /posts return, and why?",
            "The URI matches; the verb does not.",
            "405 Method Not Allowed, because the router matched the path and rejected the verb, sending an Allow header.",
        ),
        "key_points": [
            "Routes map an HTTP verb plus a URI to a controller action.",
            "Route model binding injects an Eloquent model from a path segment.",
            "Named routes keep URLs out of templates and controllers.",
            "Route::resource generates the seven standard CRUD actions.",
            "The Request object is the single entry point for input.",
        ],
        "questions": [
            ("What does Route::resource generate?", "The seven standard CRUD actions for a controller", ["A single view", "Only the index action", "A migration and a seeder"], "Route::resource registers index, create, store, show, edit, update and destroy in one call.", 0),
            ("How do you read a query parameter with a default of 1?", "$request->input('page', 1)", ["$request->query('page')", "$request->get('page', 1, 'int')", "$request->param('page')"], "input accepts a key and a default, and works for query, body and JSON payloads.", 1),
            ("What does {post} in a route URI trigger?", "Route model binding that injects an Eloquent model", ["A string parameter", "A redirect to /posts", "A 404 when missing"], "Laravel resolves the segment to a model instance before calling the controller method.", 2),
            ("Why name a route instead of hard-coding its path?", "The URL follows the rule if it changes", ["It is shorter to type", "It adds caching", "It enables HTTPS"], "route() resolves the name through the route map, so a renamed URI does not break links.", 3),
            ("What does Route::get restrict?", "The rule answers GET requests only", ["The route returns JSON only", "The route is read-only in the database", "The route skips authentication"], "Method-specific helpers register the rule with that verb, so other verbs get a 405.", 1),
            ("Which object gives access to the incoming request inside a controller?", "The Request instance injected or the request() helper", ["A global array shared by all requests", "The config object", "The response object"], "The request is bound to the current request lifecycle, not a shared global.", 2),
            ("What does abort(404) do inside a controller?", "Stops execution and returns a 404 response", ["Returns null to the client", "Redirects to the home page", "Logs and continues"], "abort throws an HttpException that Laravel renders as the matching error response.", 3),
            ("Why does a POST-only route return 405 to GET?", "The path exists but not for that verb", ["The route has a typo", "The client sent no body", "Flask caches the error"], "The router distinguishes an unknown path (404) from a known path with a wrong verb (405).", 0),
        ],
    },
    {
        "title": "Eloquent ORM",
        "description": "Map database rows to objects and express queries through a fluent builder.",
        "reading": [
            "Eloquent is an active record ORM: each model wraps a table and instances represent rows. Relationships such as hasMany and belongsTo are declared as methods and loaded lazily or eagerly.",
            "Queries are built with a fluent API: Model::where(...)->orderBy(...)->get(). Scopes, accessors and mutators keep transformation logic next to the data it affects.",
        ],
        "why": "A good ORM removes boilerplate SQL while keeping queries readable and testable, and Eloquent's conventions make the common cases almost free.",
        "use_cases": [
            ("Listing with filters", "A controller builds a query from request parameters and paginates the result."),
            ("Nested data", "Eager loading related models avoids the N+1 problem on a listing page."),
        ],
        "sections": [
            (
                "A model and a relationship",
                "hasMany returns a relation that can be queried or loaded.",
                "class Post extends Model\n{\n    protected $fillable = ['title', 'body'];\n\n    public function comments()\n    {\n        return $this->hasMany(Comment::class);\n    }\n}\n\n$posts = Post::with('comments')->get();",
                "Loads posts and their comments in two queries",
            ),
            (
                "Fluent querying",
                "Constraints chain into a single SQL statement.",
                "$users = User::where('active', true)\n    ->where('created_at', '>', now()->subMonth())\n    ->orderBy('name')\n    ->paginate(15);",
                "SELECT ... FROM users WHERE active = 1 AND created_at > ? ORDER BY name",
            ),
        ],
        "mistakes": [
            (
                "N+1 queries in a loop",
                "Accessing a relation inside a foreach triggers one query per row.",
                "Use with() to eager-load the relation in the original query.",
            ),
            (
                "Mass-assigning without $fillable or $guarded",
                "A crafted request can set columns you did not intend to expose.",
                "Declare $fillable explicitly and validate input before filling.",
            ),
        ],
        "challenge": (
            "Why does with('comments') help?",
            "A listing shows 50 posts and their comment count. Compare the query count with and without with().",
            "Count the queries, not the rows.",
            "Without with(): 1 + 50 queries. With with(): 2 queries (posts, then comments for those posts).",
        ),
        "key_points": [
            "Models wrap tables and instances wrap rows.",
            "Relationships are methods returning relation objects.",
            "Eager loading avoids N+1 queries.",
            "$fillable guards mass assignment.",
            "Scopes encapsulate reusable query constraints.",
        ],
        "questions": [
            ("What does Post::with('comments') do?", "Eager-loads the comments relation", ["Deletes the comments", "Creates a comment", "Renames the table"], "with() loads the related models in the same query plan, avoiding extra queries later.", 0),
            ("How do you avoid mass-assignment vulnerabilities?", "Declare the $fillable columns explicitly", ["Disable CSRF", "Use raw SQL", "Store input in the session"], "Mass assignment only fills columns listed in $fillable (or all except $guarded).", 1),
            ("What is the N+1 problem?", "One query for the list plus one per row for a relation", ["A missing index", "A slow join", "A transaction deadlock"], "Accessing a lazy relation inside a loop issues one query per iteration.", 2),
            ("Which method paginates a query result?", "paginate(15)", ["limit(15)->get()", "chunk(15)", "slice(15)"], "paginate returns a paginator with metadata and renders page links automatically.", 3),
            ("Where do reusable query constraints live?", "In local or global scopes on the model", ["In the controller", "In a view composer", "In a middleware"], "Scopes keep query logic with the model and chain like any other method.", 1),
            ("What does $table override?", "The database table name inferred from the model", ["The primary key", "The connection", "The fillable list"], "By default Laravel pluralises the class name; $table sets it explicitly.", 2),
            ("How do you create a row from validated input?", "Model::create($validated)", ["new Model; $m->save()", "DB::insert(...)", "Model::fill($validated)"], "create instantiates and saves in one call when mass assignment is allowed.", 3),
            ("What is an accessor used for?", "Transforming an attribute when it is read", ["Renaming a column", "Adding an index", "Caching a query"], "getFooAttribute runs when $model->foo is read, keeping formatting in the model.", 0),
        ],
    },
    {
        "title": "Blade templates",
        "description": "Render HTML with inheritance, components and safe output.",
        "reading": [
            "Blade is Laravel's templating engine. It compiles to plain PHP and caches the result, so there is no runtime overhead. Templates use {{ }} for escaped output and {!! !!} for raw output.",
            "Layouts are shared through @extends and @section, while components and slots keep reusable pieces small. Directives such as @if, @foreach and @auth keep control flow readable.",
        ],
        "why": "Templates are where data meets markup. Blade's inheritance and components keep layouts in one place and prevent the duplication that makes a UI hard to change.",
        "use_cases": [
            ("Shared layout", "A layout holds the navigation and each page fills the content section."),
            ("Reusable components", "A card component renders the same markup for posts, products and users."),
        ],
        "sections": [
            (
                "Inheritance in two files",
                "The child declares which sections it fills; the rest comes from the parent.",
                "{{-- layouts/app.blade.php --}}\n<html><body>\n    @yield('content')\n</body></html>\n\n{{-- posts/show.blade.php --}}\n@extends('layouts.app')\n@section('content')\n    <h1>{{ $post->title }}</h1>\n@endsection",
                "Renders the layout with the post title inside content",
            ),
            (
                "Escaping and raw output",
                "Double braces escape; the {!! !!} form outputs raw HTML and needs trusted input.",
                "{{ $user->name }}          {{-- escaped --}}\n{!! $trustedHtml !!}       {{-- raw, dangerous on user input --}}\n<x-alert type=\"error\" :message=\"$msg\" />",
                "&lt;script&gt; vs <script>",
            ),
        ],
        "mistakes": [
            (
                "Disabling escaping for convenience",
                "Any user-controlled value becomes script, which is stored XSS.",
                "Keep {{ }} for user data and reserve {!! !!} for HTML you generated yourself.",
            ),
            (
                "Querying the database inside a template",
                "Templates get hard to test and hide slow queries in the view layer.",
                "Prepare the data in the controller and pass a plain structure to the view.",
            ),
        ],
        "challenge": (
            "Which value is escaped?",
            "A controller passes comment='<b>hi</b>' and the template uses {{ $comment }}. What reaches the browser?",
            "Autoescaping is on by default for {{ }}.",
            "&lt;b&gt;hi&lt;/b&gt; - the tags show as text, not interpreted.",
        ),
        "key_points": [
            "Blade compiles to PHP and caches the result.",
            "@extends and @section share a layout between pages.",
            "{{ }} escapes output; {!! !!} does not.",
            "Components and slots keep reusable pieces small.",
            "Directives keep control flow readable.",
        ],
        "questions": [
            ("Where does Blade search for templates by default?", "The resources/views folder", ["The public folder", "The storage folder", "The routes folder"], "Views live under resources/views, and dot notation maps to subfolders.", 0),
            ("What does @extends('layouts.app') do?", "Makes the current template fill the sections of the parent", ["Copies the parent into the page", "Imports a macro", "Includes a partial at that point"], "extends sets up inheritance: the parent renders and the child supplies the sections it overrides.", 1),
            ("What happens to a variable containing <b>hi</b> in {{ }}?", "It is printed as escaped text", ["It becomes bold", "It is removed", "It raises a template error"], "Blade escapes the value, so the tags render as visible text.", 2),
            ("When is {!! !!} acceptable?", "Only on HTML you generated or sanitised yourself", ["On any user comment", "On every variable to speed up rendering", "Never, because it does not exist"], "Raw output marks a value as trusted markup; using it on user input creates XSS.", 3),
            ("How does a Blade template iterate a list?", "@foreach ($items as $item) ... @endforeach", ["{{ foreach $items }}", "{% for item in items %}", "@loop $items"], "Control flow uses directives with @, while {{ }} only outputs values.", 1),
            ("Why keep queries out of templates?", "Templates should only format data the controller prepared", ["Blade cannot call PHP functions", "Queries are slower in HTML", "Laravel forbids it at startup"], "A template that fetches data is untestable and hides latency.", 2),
            ("What does the public folder usually hold?", "CSS, JavaScript and images served to the browser", ["Templates", "Migrations", "PHP modules"], "Assets under public are served directly by the web server.", 3),
            ("Which directive renders a component?", "<x-alert /> or @component", ["@include('alert')", "@yield('alert')", "{{ alert }}"], "Components are invoked as tags or with @component and receive data through props.", 0),
        ],
    },
    {
        "title": "Middleware and requests",
        "description": "Run code before and after a request and protect routes with guards.",
        "reading": [
            "Middleware is a layer around the request: it runs before the controller and can alter the response on the way out. Authentication, CORS, rate limiting and logging are all middleware.",
            "Laravel ships a stack in the kernel, and you register your own with a closure or a class. Middleware can be global, assigned to routes or grouped, and it receives the request plus a closure that calls the next layer.",
        ],
        "why": "Cross-cutting concerns belong in middleware, not in controllers. Centralising them keeps actions small and makes the request pipeline explicit and testable.",
        "use_cases": [
            ("Authentication guard", "A middleware redirects guests to the login page before the controller runs."),
            ("Request logging", "A middleware records the method, path and duration of every request."),
        ],
        "sections": [
            (
                "A class-based middleware",
                "handle receives the request and a closure to continue the pipeline.",
                "class EnsureTokenIsValid\n{\n    public function handle(Request $request, Closure $next)\n    {\n        if (! $request->bearerToken()) {\n            return response('Unauthorized', 401);\n        }\n        return $next($request);\n    }\n}",
                "Returns 401 when no bearer token is present, otherwise continues",
            ),
            (
                "Assigning middleware to routes",
                "Middleware can be attached by name, class or group.",
                "Route::get('/admin', [AdminController::class, 'index'])\n    ->middleware('auth', 'verified');\n\nRoute::middleware(['web'])->group(function () {\n    Route::get('/dashboard', ...);\n});",
                "The route runs only after auth and verified pass",
            ),
        ],
        "mistakes": [
            (
                "Doing heavy work in global middleware",
                "Every request pays the cost, even for assets and health checks.",
                "Scope middleware to the routes that need it and skip static paths.",
            ),
            (
                "Forgetting to call $next($request)",
                "The pipeline stops and the controller never runs, returning an empty response.",
                "Always return the result of $next($request) when the request should continue.",
            ),
        ],
        "challenge": (
            "Why does the order matter?",
            "A logging middleware wraps an auth middleware. In what order do they run on the way in and on the way out?",
            "Middleware is nested like onion layers.",
            "On the way in: logging, then auth. On the way out: auth, then logging.",
        ),
        "key_points": [
            "Middleware wraps the request before and after the controller.",
            "Global, route and group middleware cover different scopes.",
            "handle receives the request and a $next closure.",
            "Returning early short-circuits the pipeline.",
            "Ordering determines nested execution.",
        ],
        "questions": [
            ("What does middleware run around?", "The controller action and the response", ["Only the database query", "Only the view rendering", "Only the routing"], "Middleware wraps the whole request lifecycle, including the controller.", 0),
            ("How do you attach middleware to a single route?", "->middleware('auth')", ["->guard('auth')", "->use('auth')", "->protect('auth')"], "The middleware method accepts names, classes or groups.", 1),
            ("What happens if handle does not call $next?", "The controller never runs and the middleware's return becomes the response", ["Laravel throws an exception", "The request is retried", "The session is cleared"], "Returning without continuing short-circuits the pipeline.", 2),
            ("Where do global middleware live?", "In the $middleware array of the HTTP kernel", ["In routes/web.php", "In a controller constructor", "In .env"], "The kernel lists the middleware that runs on every request.", 3),
            ("Why keep middleware small?", "It runs on every matched request", ["Because PHP is single-threaded", "Because Blade cannot call it", "Because it replaces controllers"], "Heavy work in global middleware slows every endpoint.", 1),
            ("What is a middleware group?", "A named set of middleware applied together", ["A database transaction", "A queue of jobs", "A cache tag"], "Groups such as 'web' and 'api' bundle common middleware for a route type.", 2),
            ("How does middleware read the request body?", "Through the Request parameter like a controller", ["Through $_POST only", "Through a global variable", "Through the session"], "The same Request object is injected into handle.", 3),
            ("What is the typical use of a terminating middleware?", "Run code after the response is sent", ["Block the request", "Render a view", "Open a transaction"], "terminate runs after the response, useful for profiling or cleanup.", 0),
        ],
    },
    {
        "title": "Migrations and seeders",
        "description": "Version the database schema and fill it with test data.",
        "reading": [
            "A migration is a PHP class with up() and down() methods that describe a schema change. Running php artisan migrate applies pending migrations in order and records them in the migrations table.",
            "Seeders populate tables with initial or test data, and factories generate realistic rows for tests. Together they make the database reproducible across machines and environments.",
        ],
        "why": "A versioned schema is the only way a team changes the database safely. Migrations and seeders turn 'it works on my machine' into a repeatable setup.",
        "use_cases": [
            ("Adding a column", "A migration adds nullable columns without downtime on a small table."),
            ("Test data", "A seeder plus a factory gives every test a known starting state."),
        ],
        "sections": [
            (
                "A migration",
                "up applies the change, down reverts it.",
                "Schema::create('posts', function (Blueprint $table) {\n    $table->id();\n    $table->string('title');\n    $table->text('body');\n    $table->foreignId('user_id')->constrained();\n    $table->timestamps();\n});",
                "Creates the posts table with an auto-increment id and timestamps",
            ),
            (
                "A factory and a seeder",
                "Factories define how to build a model; seeders call them.",
                "class PostFactory extends Factory\n{\n    public function definition()\n    {\n        return ['title' => $this->faker->sentence(), 'body' => $this->faker->paragraph()];\n    }\n}\n\nPost::factory()->count(50)->create();",
                "Inserts 50 posts with fake content",
            ),
        ],
        "mistakes": [
            (
                "Editing an already-run migration",
                "Other developers and production already applied the old version, so the change silently diverges.",
                "Create a new migration that alters the table instead of editing the old one.",
            ),
            (
                "Forgetting down() or making it lossy",
                "Rollbacks fail or destroy data that cannot be recovered.",
                "Implement down() to reverse the change, and avoid destructive drops in production rollbacks.",
            ),
        ],
        "challenge": (
            "Why not just edit the database by hand?",
            "A developer adds a column directly on their local database. What breaks when the code is deployed?",
            "The schema lives in code, not in the database.",
            "The migration is missing, so other environments and the production deploy never get the column and the app crashes.",
        ),
        "key_points": [
            "Migrations version the schema in code.",
            "up applies and down reverts.",
            "Seeders populate initial or test data.",
            "Factories generate realistic rows.",
            "Never edit a migration that has already run.",
        ],
        "questions": [
            ("What do up() and down() do?", "up applies the change, down reverts it", ["up reads, down writes", "up creates, down renames", "up validates, down commits"], "A migration is reversible: up moves forward, down moves back.", 0),
            ("Where are applied migrations recorded?", "In the migrations table", ["In a JSON file", "In .env", "In the cache"], "Laravel tracks which migrations ran so it only applies new ones.", 1),
            ("What is a factory used for?", "Generating model instances with fake data", ["Compiling assets", "Running tests", "Caching queries"], "Factories define realistic attributes and create rows for tests and seeders.", 2),
            ("Why avoid editing a ran migration?", "Other environments already applied the old version", ["It is slower", "It breaks Blade", "It clears the cache"], "Editing causes silent divergence between local and production schemas.", 3),
            ("What does php artisan migrate:fresh do?", "Drops all tables and re-runs all migrations", ["Rolls back one step", "Seeds the database", "Caches config"], "fresh rebuilds the schema from scratch, useful in development.", 1),
            ("How do you add a column to an existing table?", "A new migration calling Schema::table", ["Edit the create migration", "Run a raw ALTER via tinker", "Change the model only"], "A new migration keeps the change versioned and reversible.", 2),
            ("What does a seeder typically do?", "Insert initial or test rows", ["Compile views", "Clear caches", "Run migrations"], "Seeders populate tables with data needed to run or test the app.", 3),
            ("Why use factories in tests?", "Each test gets a known, isolated starting state", ["To speed up queries", "To avoid migrations", "To cache models"], "Factories plus a fresh database remove leftover-state flakiness.", 0),
        ],
    },
]
