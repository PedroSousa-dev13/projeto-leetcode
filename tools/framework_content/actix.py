"""Conteudo do track Actix Web (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Server and handlers",
        "description": "Start a server, register routes and return typed responses.",
        "reading": [
            "An Actix Web app is an App built inside HttpServer::new, with services registered per route and method. The server binds an address, runs a worker per core and hands each request to the app factory.",
            "A handler is an async function whose arguments implement FromRequest and whose return type implements Responder. HttpResponse builds the status and the body, and impl Responder lets a handler return different shapes.",
        ],
        "why": "Actix Web is fast because the worker model and the typed responders avoid work at request time. Knowing the factory and the responder contract is what keeps a route predictable under concurrency.",
        "use_cases": [
            ("JSON services", "HttpResponse::Ok().json(item) is the whole response path."),
            ("Mixed responses", "impl Responder lets one handler answer with JSON or a redirect."),
        ],
        "sections": [
            (
                "A server with two routes",
                "The closure runs once per worker, so each worker builds its own App.",
                '''#[actix_web::main]
async fn main() -> std::io::Result<()> {
    HttpServer::new(|| {
        App::new()
            .route("/", web::get().to(index))
            .route("/items/{id}", web::get().to(read_item))
    })
    .bind(("127.0.0.1", 8080))?
    .run()
    .await
}

async fn index() -> impl Responder {
    HttpResponse::Ok().body("hello")
}''',
                "GET /        -> 200 hello\nGET /items/7 -> 200 {\"id\":7,...}",
            ),
            (
                "A path parameter and a status",
                "web::Path parses the segment; the response sets the status.",
                '''async fn read_item(path: web::Path<u32>) -> impl Responder {
    match repo::find(path.into_inner()).await {
        Some(item) => HttpResponse::Ok().json(item),
        None => HttpResponse::NotFound().finish(),
    }
}''',
                "GET /items/7  -> 200 {\"id\":7}\nGET /items/99 -> 404",
            ),
        ],
        "mistakes": [
            (
                "Building the app with shared mutable state outside the closure",
                "The closure moves the value, so it must be cloned or wrapped in web::Data.",
                "Create the shared object once and clone an Arc or Data into the factory.",
            ),
            (
                "Blocking inside a handler",
                "The worker thread is blocked and the other connections it serves wait.",
                "Use web::block or an async client for file and database IO.",
            ),
        ],
        "challenge": (
            "Why does the closure not compile?",
            "HttpServer::new(|| App::new().app_data(pool)) fails to compile because pool is moved. What is the fix?",
            "The closure runs per worker.",
            "Wrap the pool in web::Data and clone it inside the closure, so each worker gets a handle.",
        ),
        "key_points": [
            "HttpServer::new takes a factory run per worker.",
            "Routes map a path and a method to a handler.",
            "Handlers return impl Responder.",
            "web::Path parses the captured segment.",
            "Never block the worker thread.",
        ],
        "questions": [
            ("How often does the HttpServer::new closure run?", "Once per worker thread", ["Once per request", "Once per route", "Only at startup"], "Each worker builds its own App, which is why shared state must be cloned into the closure.", 0),
            ("What must a handler return?", "A type implementing Responder", ["A String always", "An HttpResponse only", "A Future<Output = ()>"], "The responder trait converts the value into the HTTP response, which is what makes impl Responder work.", 1),
            ("What does web::Path<u32> do?", "Parses the path segment into a u32", ["Reads the query string", "Parses the JSON body", "Reads a header"], "The extractor fails the request with a 400 when the segment does not parse.", 2),
            ("Which call returns 404 with an empty body?", "HttpResponse::NotFound().finish()", ["HttpResponse::Ok().json(None)", "HttpResponse::BadRequest().body(\"\")", "HttpResponse::NoContent().finish()"], "finish sends the status with no payload, which is the right shape for a not-found.", 3),
            ("Why must a handler avoid blocking IO?", "It blocks the worker that serves other connections", ["Actix cannot await", "Blocking panics", "The router rejects it"], "Each worker drives many connections, so a blocking call delays all of them.", 1),
            ("What does .bind((\"127.0.0.1\", 8080)) do?", "Reserves the address and port for the server", ["Connects to a database", "Registers a route", "Starts a worker"], "The bind returns the server builder, and run starts accepting connections.", 2),
            ("How does a handler return different content types?", "Return impl Responder and build the response per branch", ["Return a String only", "Use two routes", "Cast the body"], "impl Responder accepts any branch that implements the trait, such as JSON or an empty status.", 3),
            ("What does the worker count default to?", "The number of available CPU cores", ["One", "Two per core", "Sixty-four"], "One worker per core is the default, and workers(n) overrides it when the workload is mostly IO.", 0),
        ],
    },
    {
        "title": "Extractors, state and errors",
        "description": "Share state with web::Data, consume bodies and map errors to responses.",
        "reading": [
            "web::Data wraps the shared state in an Arc and is cloned into the app. A handler asks for Data<AppState> and gets the same instance in every worker.",
            "Extractors run in argument order: web::Path, web::Query, web::Json and web::Form each fail with their own status. Implementing ResponseError on your own error type gives the same treatment to domain failures.",
        ],
        "why": "State and errors are the two halves of a handler that is not a toy: one decides what every request shares, the other decides what the client is told when something fails.",
        "use_cases": [
            ("Connection pools", "Data<Pool> is cloned per worker and shared with every handler."),
            ("Domain errors", "One enum maps not-found to 404 and conflict to 409."),
        ],
        "sections": [
            (
                "Shared state with Data",
                "The state is built once and cloned into the factory.",
                '''let pool = sqlx::PgPool::connect(&dsn).await?;

HttpServer::new(move || {
    App::new()
        .app_data(web::Data::new(pool.clone()))
        .route("/items", web::get().to(list))
})

async fn list(pool: web::Data<sqlx::PgPool>) -> Result<web::Json<Vec<Item>>, MyError> {
    let items = sqlx::query_as!(Item, "select id, name from items")
        .fetch_all(pool.get_ref()).await?;
    Ok(web::Json(items))
}''',
                "Every worker clones a handle to the same pool",
            ),
            (
                "A domain error as a response",
                "ResponseError sets the status; the body stays yours.",
                '''#[derive(Debug)]
enum MyError { NotFound, Db(sqlx::Error) }

impl ResponseError for MyError {
    fn status_code(&self) -> StatusCode {
        match self {
            MyError::NotFound => StatusCode::NOT_FOUND,
            MyError::Db(_) => StatusCode::INTERNAL_SERVER_ERROR,
        }
    }

    fn error_response(&self) -> HttpResponse {
        HttpResponse::build(self.status_code())
            .json(serde_json::json!({ "error": self.to_string() }))
    }
}''',
                "A handler returning Err(MyError::NotFound) produces 404 with the JSON body",
            ),
        ],
        "mistakes": [
            (
                "Storing per-request data in the shared state",
                "The state is shared across workers and requests, so the values overwrite each other.",
                "Keep per-request values in the handler and use extensions for request-scoped data.",
            ),
            (
                "Returning the raw database error text",
                "The client learns the schema and the query, and the detail is not actionable for them.",
                "Log the error with tracing and return a generic body.",
            ),
        ],
        "challenge": (
            "Which error gets 409?",
            "A create handler fails because the unique email already exists. Which variant and status express it?",
            "The request is valid; the state conflicts.",
            "A Conflict variant mapped to 409, raised from the handler and logged separately from the validation errors.",
        ),
        "key_points": [
            "web::Data wraps shared state in an Arc.",
            "The app factory clones the handle per worker.",
            "Extractors fail with their own status codes.",
            "ResponseError maps a domain error to a response.",
            "Per-request data never belongs in shared state.",
        ],
        "questions": [
            ("What does web::Data contain?", "An Arc around the shared state", ["A mutable global", "A per-request copy", "A database connection string"], "Data is the idiomatic shared value, cloned cheaply into each worker and handler.", 0),
            ("Which extractor parses the JSON body?", "web::Json<T>", ["web::Query<T>", "web::Form<T>", "web::Path<T>"], "It deserialises with serde and rejects a bad payload with the matching client error.", 1),
            ("What does implementing ResponseError give an error type?", "A status and a response when the handler returns Err", ["Automatic retries", "Serialisation to the body", "A database transaction"], "The handler's Result is converted through the trait, so the mapping lives in one place.", 2),
            ("Why is per-request data in web::Data a bug?", "The state is shared across requests and workers", ["Data is immutable", "It cannot hold structs", "It is dropped after the first request"], "Concurrent requests would overwrite each other's values, which is a data race in the logic.", 3),
            ("What does error_response let you customise?", "The response body and headers for the error", ["The status only", "The log level", "The retry policy"], "The trait method builds the full response, which is where a JSON shape is chosen.", 1),
            ("Which status fits a malformed JSON body?", "400 Bad Request", ["415 Unsupported Media Type", "409 Conflict", "501 Not Implemented"], "The extractor reports a payload it cannot parse as a client error.", 2),
            ("What should the client see for an internal database failure?", "A generic 500 message", ["The SQL statement", "The connection string", "A stack trace"], "The detail belongs in the log; the response stays stable and safe.", 3),
            ("How do extractors report their failures?", "Through the extractor's error type, which becomes a response", ["By panicking", "By returning a String", "Through a global handler only"], "Each extractor has an error that implements ResponseError, so a bad path or body never reaches the handler.", 0),
        ],
    },
    {
        "title": "Middleware and scopes",
        "description": "Group routes under a scope and wrap them with logging, compression and guards.",
        "reading": [
            "web::scope groups services under a prefix, so /api/users is declared once. Guards decide whether a route matches at all, which is how a host or a header condition is expressed.",
            "Middleware wraps the service: wrap with a middleware factory for real work, wrap_fn for a closure in a test or a small app. The order of registration is the order in which the request passes through them.",
        ],
        "why": "Without scopes and middleware, every route repeats its prefix and its cross-cutting code. With them, the app has one place for the API surface and one place for logging and compression.",
        "use_cases": [
            ("Versioned API", "web::scope(\"/api/v1\") keeps the prefix out of every handler."),
            ("Access logs", "The Logger middleware writes one line per request."),
        ],
        "sections": [
            (
                "A scope with a guard",
                "Only requests to that host reach the scope.",
                '''App::new()
    .service(
        web::scope("/api/v1")
            .service(web::resource("/items").route(web::get().to(list)))
    )
    .wrap(middleware::Logger::default())
    .wrap(middleware::Compress::default())''',
                "GET /api/v1/items -> 200\nGET /items        -> 404",
            ),
            (
                "A closure middleware",
                "wrap_fn sees the request and can short-circuit before the handler.",
                '''App::new()
    .wrap_fn(|req, srv| {
        let started = std::time::Instant::now();
        let fut = srv.call(req);
        async move {
            let res = fut.await?;
            tracing::info!("{}ms", started.elapsed().as_millis());
            Ok(res)
        }
    })''',
                "Each request logs its duration after the handler finishes",
            ),
        ],
        "mistakes": [
            (
                "Wrapping after the service it should protect",
                "Middleware applies to the services registered before the wrap in some cases and to none in others, so the route is unprotected.",
                "Register wrap once on the App or scope, and verify with a request.",
            ),
            (
                "Using a guard for authorization",
                "A guard decides matching, not permission, and the error is a 404 rather than a 403.",
                "Check permission inside the handler or a middleware and return the right status.",
            ),
        ],
        "challenge": (
            "Why does the log line appear before the handler?",
            "A wrap_fn logs and then calls srv.call(req) without awaiting. The line shows up before the work. Why?",
            "The future has not been driven yet.",
            "srv.call returns a future; the log must happen after fut.await inside the async block.",
        ),
        "key_points": [
            "web::scope prefixes the routes once.",
            "Guards decide whether a route matches.",
            "wrap applies a middleware to the app or the scope.",
            "wrap_fn is the closure form for small cases.",
            "A guard is not an authorization check.",
        ],
        "questions": [
            ("What does web::scope(\"/api\") do?", "Prefixes the routes registered inside it", ["Adds an authorization check", "Creates a new server", "Adds a header"], "The scope builds the full path from the prefix and the inner resource paths.", 0),
            ("What decides whether a route matches at all?", "A guard", ["A middleware", "A responder", "An extractor"], "Guards are predicates over the request, evaluated before the handler is chosen.", 1),
            ("Where should authorization be enforced?", "In the handler or a middleware, with a 403 response", ["In a guard, which returns 404", "In the router table", "In the client"], "A guard hides the route (404), which is a different answer from a permission denial (403).", 2),
            ("What happens when middleware is registered with wrap?", "It wraps the services of that app or scope", ["It creates a new worker", "It replaces the handler", "It runs once at startup"], "The chain runs around the matched service, in registration order.", 3),
            ("Why must a closure middleware await the inner call?", "The future does no work until it is polled", ["Actix requires two calls", "The request is cloned", "The handler runs eagerly"], "srv.call returns a future; without awaiting it the work never happens and the order looks wrong.", 1),
            ("What does middleware::Logger write?", "One access line per request with status and timing", ["The response body", "The database queries", "A stack trace"], "It is the standard access log, and it is usually the first observability layer added.", 2),
            ("What does Compress do?", "Compresses responses when the client accepts it", ["Compresses the database", "Compresses the binary", "Compresses the logs"], "It negotiates the encoding from Accept-Encoding and applies it to the response body.", 3),
            ("Why group routes in a scope rather than repeating the prefix?", "One place owns the prefix and the shared middleware", ["Scopes are faster", "Handlers cannot take paths", "Guards require a scope"], "A rename or a new middleware touches one line instead of every route.", 0),
        ],
    },
    {
        "title": "Testing the app",
        "description": "Boot the app in-process, send TestRequests and assert status and JSON.",
        "reading": [
            "actix_web::test exposes init_service and call_service, plus TestRequest builders. The app is created in the test process, so no socket and no worker pool are involved.",
            "The response body is read with test::read_body or test::read_body_json. For a handler that needs state, build the service with the same app_data as production, usually a test pool.",
        ],
        "why": "In-process tests run in milliseconds and exercise the real routing, extractors and error mapping, which is exactly the layer where Actix Web mistakes hide.",
        "use_cases": [
            ("Route tests", "Assert a 404 and a 200 without starting a server."),
            ("Body tests", "Assert the JSON field by field with read_body_json."),
        ],
        "sections": [
            (
                "A request through the app",
                "The service is initialised once per test and the request is built by the test helper.",
                '''#[actix_web::test]
async fn missing_item_is_404() {
    let app = test::init_service(
        App::new().route("/items/{id}", web::get().to(read_item))
    ).await;

    let req = test::TestRequest::get().uri("/items/99").to_request();
    let res = test::call_service(&app, req).await;
    assert_eq!(res.status(), StatusCode::NOT_FOUND);
}''',
                "test missing_item_is_404 ... ok",
            ),
            (
                "Asserting the JSON",
                "The body is deserialised into the same type the client would use.",
                '''let body: Item = test::read_body_json(res).await;
assert_eq!(body.id, 7);''',
                "The assertion names the field, not the raw string",
            ),
        ],
        "mistakes": [
            (
                "Testing with a real database and real network",
                "The suite becomes slow, flaky and unsafe to run against production.",
                "Register a test pool in app_data and keep external calls behind a trait.",
            ),
            (
                "Asserting the whole body string",
                "Field order and whitespace break the test for a harmless change.",
                "Deserialise the body and assert the fields that matter.",
            ),
        ],
        "challenge": (
            "Why does the test hang?",
            "A test calls test::call_service on a service whose handler queries a database that is not reachable. Why does the test not fail quickly?",
            "There is no timeout in the test harness.",
            "Point app_data at a test pool, and keep a timeout so a hung dependency fails the test instead of blocking it.",
        ),
        "key_points": [
            "init_service builds the app in-process.",
            "TestRequest builds a request without a socket.",
            "call_service returns the response.",
            "read_body_json deserialises into a type.",
            "Test state mirrors production state.",
        ],
        "questions": [
            ("What does test::init_service do?", "Builds the app inside the test process", ["Starts a TCP server", "Runs the migrations", "Starts a worker pool"], "The service is driven directly by the test, which keeps the test fast and isolated.", 0),
            ("How is a request built in a test?", "test::TestRequest::get().uri(...).to_request()", ["http::Request::new(())", "TestRequest::new().send()", "A raw socket write"], "The builder sets the method, URI, headers and body, then converts to a Request.", 1),
            ("What does test::read_body_json do?", "Buffers the body and deserialises it into the target type", ["Parses the query string", "Reads the headers", "Returns the status"], "It collects the stream and applies serde, which is why the assertion is typed.", 2),
            ("Why is a test pool registered with app_data?", "The handlers need the same shape of state as production", ["Tests cannot use Data", "It speeds up the router", "It disables the logger"], "A handler that extracts Data<Pool> needs that data present, otherwise the request fails before the logic.", 3),
            ("What does call_service return?", "A ServiceResponse with the status and body", ["A String", "A Future that must be spawned", "A worker handle"], "The response is awaited and then inspected for the status and, if desired, the body.", 1),
            ("Which assertion is robust to field order?", "Deserialise the JSON and compare fields", ["Compare the raw string", "Compare the content length", "Compare the header order"], "A typed comparison ignores formatting and order, so it fails only on a real change.", 2),
            ("Why avoid a real network in tests?", "It makes the suite slow and dependent on an environment", ["Actix cannot use the network in tests", "The router requires HTTPS", "Sockets are not allowed"], "In-process tests are deterministic and can run anywhere, including CI without services.", 3),
            ("What should a test for a creation route assert?", "201, the Location header and the body", ["Only the status", "Only the body", "The access log"], "The three together are what a client depends on.", 0),
        ],
    },
    {
        "title": "Workers, blocking work and shutdown",
        "description": "Size the worker pool, move blocking calls off it and stop the server cleanly.",
        "reading": [
            "HttpServer runs workers(n), one per core by default, and each worker is a single-threaded runtime that multiplexes its connections. A blocking call on that thread stops every connection the worker serves.",
            "web::block sends a closure to the blocking pool, which is the place for file IO and synchronous libraries. shutdown_timeout gives in-flight requests a grace period on SIGTERM.",
        ],
        "why": "The performance of an Actix Web service is decided by what runs on the worker threads. One blocking call turns a fast server into one that stalls under trivial concurrency.",
        "use_cases": [
            ("CPU-heavy work", "web::block for hashing or image processing, keeping the worker responsive."),
            ("Rolling deploys", "A shutdown timeout lets in-flight requests finish."),
        ],
        "sections": [
            (
                "Blocking work off the worker",
                "The closure runs on the blocking pool; the handler awaits the result.",
                '''async fn hash(body: web::Bytes) -> Result<String, actix_web::Error> {
    let digest = web::block(move || expensive_hash(&body))
        .await
        .map_err(actix_web::error::ErrorInternalServerError)?;
    Ok(digest)
}''',
                "The worker keeps serving other requests while the hash runs",
            ),
            (
                "A timed shutdown",
                "The server stops accepting and waits up to the timeout.",
                '''HttpServer::new(app)
    .bind(("0.0.0.0", 8080))?
    .workers(4)
    .shutdown_timeout(30)
    .run()
    .await''',
                "SIGTERM -> new connections refused, in-flight requests get 30 seconds",
            ),
        ],
        "mistakes": [
            (
                "Using std::fs inside a handler",
                "The worker thread blocks on disk IO and its other connections wait.",
                "Use tokio::fs or web::block for synchronous file access.",
            ),
            (
                "Setting workers to a large number on a small machine",
                "Oversubscription adds context switching and memory without throughput.",
                "Start with the default per-core value and tune with a load test.",
            ),
        ],
        "challenge": (
            "Why does throughput collapse at ten clients?",
            "A handler calls a synchronous library that sleeps for 100 ms, and the server has two workers. What happens with ten concurrent requests?",
            "Each worker is stuck in the sleep.",
            "The requests queue behind two blocked workers; wrapping the call in web::block keeps the workers free.",
        ),
        "key_points": [
            "One worker per core by default.",
            "A worker is single-threaded and multiplexes connections.",
            "web::block moves blocking work to a pool.",
            "shutdown_timeout drains in-flight requests.",
            "Tune the worker count with a load test.",
        ],
        "questions": [
            ("How many workers does HttpServer start by default?", "One per available CPU core", ["Exactly one", "One per connection", "One per route"], "The default matches the cores, and workers(n) overrides it for IO-heavy workloads.", 0),
            ("What happens when a handler blocks its worker?", "Every connection on that worker waits", ["Only that request waits", "A new worker starts", "The request is retried"], "The worker is single-threaded, so a blocking call stalls all of its connections.", 1),
            ("What does web::block do?", "Runs a closure on the blocking thread pool", ["Spawns a new worker", "Retries the closure", "Blocks the caller"], "The handler awaits the result while the worker keeps serving, which is the supported way to do sync work.", 2),
            ("What does shutdown_timeout control?", "How long in-flight requests may finish during shutdown", ["The request timeout", "The connection idle time", "The worker count"], "It gives a grace period on SIGTERM, so a deploy does not cut responses.", 3),
            ("Which call is safe for file IO in a handler?", "tokio::fs", ["std::fs::read_to_string", "A blocking loop", "std::thread::sleep"], "The async variant yields to the runtime instead of blocking the worker thread.", 1),
            ("Why can a higher worker count be slower?", "Context switching and memory grow without more parallelism", ["Workers share a lock by default", "Actix caps the pool at four", "Each worker opens all ports"], "Performance comes from the cores; oversubscription adds overhead without throughput.", 2),
            ("What does web::block return?", "A future resolving to the closure's result", ["The result directly", "A worker handle", "A join handle"], "The call is asynchronous, so the handler awaits it and maps the error itself.", 3),
            ("What is a cancellation-safe handler in Actix?", "One that leaves no work half-done if the future is dropped", ["One that never awaits", "One that always returns 200", "One that uses a global lock"], "A dropped future must not leave a lock held or a file half-written.", 0),
        ],
    },
]
