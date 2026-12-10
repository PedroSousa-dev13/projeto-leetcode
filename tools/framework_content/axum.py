"""Conteudo do track Axum (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Router and handlers",
        "description": "Route a request to an async function and return a typed response.",
        "reading": [
            "An axum handler is an async function whose arguments are extractors and whose return type implements IntoResponse. A handler that does not satisfy this simply does not compile.",
            "Router::new().route(\"/items\", get(list).post(create)) attaches method routers to a path. Path parameters use braces, and a Path<T> extractor parses them into a Rust type before the handler runs.",
        ],
        "why": "The type system does most of the web plumbing here: if the extractors and the response type agree, the request is already parsed and the response is already correct. Reading that contract is how you read an axum app.",
        "use_cases": [
            ("JSON services", "A handler returns (StatusCode, Json<T>) and the type is the contract."),
            ("Typed routes", "Path<u32> rejects a non-numeric id before your code runs."),
        ],
        "sections": [
            (
                "A route with a typed path parameter",
                "Braces name the parameter; the extractor parses it.",
                '''use axum::{extract::Path, http::StatusCode, Json};
use serde::Serialize;

#[derive(Serialize)]
struct Item { id: u32, name: String }

async fn read_item(Path(id): Path<u32>) -> Result<Json<Item>, StatusCode> {
    let item = repo::find(id).await.ok_or(StatusCode::NOT_FOUND)?;
    Ok(Json(item))
}

let app = Router::new().route("/items/{id}", get(read_item));''',
                "GET /items/7  -> 200 {\"id\":7,\"name\":\"x\"}\nGET /items/99 -> 404\nGET /items/abc -> 400",
            ),
            (
                "Two methods on one path",
                "The method router chains the verbs; each one has its own handler.",
                '''let app = Router::new()
    .route("/items", get(list_items).post(create_item))
    .route("/items/{id}", get(read_item).delete(delete_item));''',
                "GET /items -> 200\nPOST /items -> 201\nPUT /items -> 405 Method Not Allowed",
            ),
        ],
        "mistakes": [
            (
                "Making a blocking call inside a handler",
                "The async runtime thread is blocked and other tasks on it stall.",
                "Use tokio::task::spawn_blocking or an async client for IO.",
            ),
            (
                "Registering the same path twice",
                "The router panics at startup because the path already has a method router.",
                "Chain the verbs in one route call, or use merge for separate routers.",
            ),
        ],
        "challenge": (
            "Why does the handler not compile?",
            "async fn read(Path(id): Path<u32>) -> Item returns the struct directly. What does the compiler want?",
            "The return type must implement IntoResponse.",
            "Wrap it, for example -> Json<Item>, or return (StatusCode::OK, Json(item)).",
        ),
        "key_points": [
            "A handler is an async function of extractors returning IntoResponse.",
            "route() takes a path and a method router.",
            "Braces declare path parameters; Path<T> parses them.",
            "Result<_, StatusCode> is a valid handler return type.",
            "Registering a path twice panics at startup.",
        ],
        "questions": [
            ("What must a handler's return type implement?", "IntoResponse", ["Serialize only", "Clone", "Future<Output = ()>"], "The router converts the return value into an HTTP response, which is what the trait provides.", 0),
            ("How do you attach GET and POST to the same path?", "get(list).post(create) in one route call", ["Two route calls with the same path", "Two routers with the same path", "A middleware switch"], "The method router chains the verbs; a second route call for the same path panics.", 1),
            ("What does Path(id): Path<u32> do?", "Parses the path segment into a u32 or rejects the request", ["Reads a query parameter", "Reads the body as a number", "Converts the response"], "The extractor deserialises the captured segment; a failure becomes a rejection response before the handler runs.", 2),
            ("Which runtime does an axum app use by default?", "tokio", ["async-std", "smol", "The standard library runtime"], "axum is built on hyper and tokio, and handlers are tokio tasks.", 3),
            ("What does a 405 response mean here?", "The path exists but not for that method", ["The path is missing", "The handler panicked", "The body was invalid"], "The method router matched the path and found no handler for the verb.", 1),
            ("What happens when a path is registered twice?", "The router panics while building", ["The last registration wins", "The request returns 500", "Both handlers run"], "axum refuses the ambiguity at construction time, which is a startup failure rather than a runtime surprise.", 2),
            ("How does a handler return 201 with a body?", "(StatusCode::CREATED, Json(item))", ["Json(item) with a header macro", "A String containing the status", "StatusCode::CREATED alone"], "The tuple implements IntoResponse: the status is applied and the JSON is serialised as the body.", 3),
            ("Why is the extractor order significant?", "Only the last argument may consume the body", ["Extractors must be alphabetical", "The first one sets the status", "Path cannot follow Query"], "The body can be read once, so a body-consuming extractor such as Json must come last.", 0),
        ],
    },
    {
        "title": "State, errors and layers",
        "description": "Share a pool, turn errors into responses and add middleware with tower.",
        "reading": [
            "Handlers are cloned per request, so shared state is an Arc<AppState> or a pool, which is already cheap to clone. with_state attaches it and State<Arc<AppState>> extracts it.",
            "A custom error type becomes an HTTP response by implementing IntoResponse: map each variant to a status and a JSON body. Layers from tower add logging, timeouts and compression around the router.",
        ],
        "why": "State and errors are where an axum service grows up: the compiler forces the state type through every route, and one error enum keeps status codes consistent across endpoints.",
        "use_cases": [
            ("Connection pools", "sqlx::PgPool in AppState, cloned per handler for free."),
            ("Consistent errors", "One enum maps validation to 400, missing to 404 and internal to 500."),
        ],
        "sections": [
            (
                "Shared state",
                "with_state fixes the state type; the extractor pulls it out.",
                '''#[derive(Clone)]
struct AppState { pool: PgPool }

async fn list(State(state): State<AppState>) -> Result<Json<Vec<Item>>, AppError> {
    let items = sqlx::query_as::<_, Item>("select id, name from items")
        .fetch_all(&state.pool).await?;
    Ok(Json(items))
}

let app = Router::new()
    .route("/items", get(list))
    .with_state(AppState { pool });''',
                "Each handler receives a clone of AppState, which shares the same pool",
            ),
            (
                "One error type",
                "The enum owns the mapping from failure to status.",
                '''enum AppError { NotFound, Db(sqlx::Error) }

impl IntoResponse for AppError {
    fn into_response(self) -> Response {
        let (status, msg) = match self {
            AppError::NotFound => (StatusCode::NOT_FOUND, "not found"),
            AppError::Db(e) => {
                tracing::error!(?e, "database error");
                (StatusCode::INTERNAL_SERVER_ERROR, "internal error")
            }
        };
        (status, Json(serde_json::json!({ "error": msg }))).into_response()
    }
}''',
                "GET /items/99 -> 404 {\"error\":\"not found\"}\nDB down -> 500 {\"error\":\"internal error\"}",
            ),
        ],
        "mistakes": [
            (
                "Returning the internal error message to the client",
                "SQL and paths leak, and the client cannot act on them anyway.",
                "Log the detail with tracing and return a generic message.",
            ),
            (
                "Putting a layer in the wrong place",
                "A layer applied after with_state or outside the router does not wrap the routes you expect.",
                "Apply layer on the router that contains the routes, before with_state when the layer needs the state.",
            ),
        ],
        "challenge": (
            "Which status for a bad payload?",
            "A handler receives valid JSON but a negative quantity. Where should the 422 come from?",
            "The type parsed; the value is wrong.",
            "From the handler's own validation, through the AppError enum, not from the JSON extractor.",
        ),
        "key_points": [
            "State is cloned per request, so it should be cheap to clone.",
            "with_state fixes the router's state type.",
            "IntoResponse on an error enum centralises the status mapping.",
            "Layers add cross-cutting behaviour around routes.",
            "Log details, return generic messages.",
        ],
        "questions": [
            ("Why is Arc<AppState> the usual shared state?", "Cloning it is cheap and all handlers share the same data", ["It makes the state mutable", "It serialises the state", "It is required by the trait"], "Every request clones the state, so an Arc (or a pool, which is already an Arc internally) avoids deep copies.", 0),
            ("How does a custom error become an HTTP response?", "Implement IntoResponse for it", ["Derive Serialize", "Wrap it in anyhow", "Implement Clone"], "The handler returns Result<_, AppError>, and IntoResponse decides the status and body for each variant.", 1),
            ("What does .layer(TraceLayer::new_for_http()) add?", "Request and response tracing for each call", ["JSON parsing", "A database pool", "Route matching"], "The tower-http layer logs method, path, status and latency, which is the base of observability.", 2),
            ("What does .nest(\"/api\", api) do?", "Mounts the routes under the prefix", ["Merges the routers at the same paths", "Adds a middleware", "Renames the handlers"], "Nesting keeps the child paths relative; merge combines routes without a prefix.", 3),
            ("What does with_state do to the router type?", "Fixes the state type so handlers can extract it", ["Clones the state per route", "Starts the server", "Adds a layer"], "Before it, the router is generic over the state; after it, the concrete type is set.", 1),
            ("Why return a generic 500 message?", "Internal details help attackers and do not help the client", ["The client cannot read JSON", "axum rejects long messages", "It saves a log line"], "The detail goes to the log; the client gets a stable contract.", 2),
            ("Which error should be 422 rather than 400?", "A well-formed body whose values violate a business rule", ["A body that is not valid JSON", "A missing path parameter", "An unknown route"], "The syntax was fine, the semantics were not, so the request is unprocessable rather than malformed.", 3),
            ("What is the risk of a global timeout layer that is too short?", "Legitimate slow requests are cancelled", ["The router stops compiling", "Layers run twice", "State is lost"], "A timeout is a policy decision: too tight and correct requests fail under normal load.", 0),
        ],
    },
    {
        "title": "Extractors and JSON bodies",
        "description": "Consume bodies once, reject bad input with the right status and validate what parsed.",
        "reading": [
            "Json<T> deserialises the body with serde and rejects a wrong content type with 415 and a malformed payload with 422. Query<T> does the same for the query string, and both report the failing field.",
            "The body can be consumed once, so a body extractor must be the last argument. For validation beyond serde, implement FromRequest on a newtype or validate explicitly in the handler.",
        ],
        "why": "Most of the input handling in an API is parsing and rejecting. Using the built-in extractors keeps that code out of the handler and gives clients consistent error statuses for free.",
        "use_cases": [
            ("Search endpoints", "Query<Search> with optional fields and defaults from serde."),
            ("Validated payloads", "A newtype that rejects a negative quantity before the handler sees it."),
        ],
        "sections": [
            (
                "A typed body and a typed query",
                "serde owns the shape; the extractors own the parsing.",
                '''#[derive(Deserialize)]
struct Create { name: String, price: f64 }

#[derive(Deserialize)]
struct Search { page: Option<u32>, q: Option<String> }

async fn create(Json(body): Json<Create>) -> (StatusCode, Json<Create>) {
    (StatusCode::CREATED, Json(body))
}

async fn search(Query(s): Query<Search>) -> Json<u32> {
    Json(s.page.unwrap_or(1))
}''',
                "POST {name,price} -> 201\nPOST text/plain -> 415\nGET /items?page=2 -> 2",
            ),
            (
                "A validating extractor",
                "FromRequest runs the check and returns the rejection itself.",
                '''struct Positive(f64);

impl<S: Send + Sync> FromRequest<S> for Positive {
    type Rejection = (StatusCode, &'static str);

    async fn from_request(req: Request, state: &S) -> Result<Self, Self::Rejection> {
        let Json(v): Json<f64> = Json::from_request(req, state).await
            .map_err(|_| (StatusCode::BAD_REQUEST, "expected a number"))?;
        if v <= 0.0 {
            return Err((StatusCode::UNPROCESSABLE_ENTITY, "must be positive"));
        }
        Ok(Positive(v))
    }
}''',
                "POST -1 -> 422 {\"detail\":\"must be positive\"}",
            ),
        ],
        "mistakes": [
            (
                "Putting Json<T> before another extractor",
                "The body is consumed and the following extractor cannot run, so the handler does not compile.",
                "Keep the body extractor last, and read headers or state before it.",
            ),
            (
                "Trusting serde for business rules",
                "Deserialisation proves the shape, not that a quantity is positive or a date is in the future.",
                "Validate in the handler or in a custom extractor and map the failure to 422.",
            ),
        ],
        "challenge": (
            "Which status for the wrong content type?",
            "A client posts form data to an endpoint that expects Json<T>. Which status does axum return, and why not 400?",
            "The extractor distinguishes an unsupported type from a malformed body.",
            "415 Unsupported Media Type - the body may be perfectly valid, it is just not the declared type.",
        ),
        "key_points": [
            "Json<T> parses the body with serde.",
            "A wrong content type gives 415; malformed JSON gives 422.",
            "Query<T> parses and defaults the query string.",
            "The body extractor must be last.",
            "Custom extractors implement FromRequest.",
        ],
        "questions": [
            ("What status does Json<T> return for the wrong content type?", "415 Unsupported Media Type", ["400 Bad Request", "422 Unprocessable Entity", "406 Not Acceptable"], "The extractor checks the header before parsing, and the payload may well be valid in another format.", 0),
            ("What status does a malformed JSON body produce?", "400 Bad Request", ["415 Unsupported Media Type", "500 Internal Server Error", "406 Not Acceptable"], "A body that cannot be parsed is a client error in its syntax, which axum reports as a 400 rejection.", 1),
            ("Why must Json<T> be the last argument?", "The body can only be consumed once", ["It must run after State", "Query needs the body", "Order does not matter"], "Extractors that read the body take ownership of it, so nothing after them can read it again.", 2),
            ("What does Query<Search> do with an absent optional field?", "Leaves it as None when the type is Option", ["Fails the request", "Uses an empty string", "Reads it from the body"], "serde treats Option as optional, which is how defaults and optional filters are expressed.", 3),
            ("What is a rejection in axum?", "The error type an extractor returns when parsing fails", ["A panic in the handler", "A middleware failure", "A closed connection"], "Each extractor declares its rejection, and the default implementation turns it into a response.", 1),
            ("When is a custom extractor worth it?", "When the same validation applies to several handlers", ["When the body is large", "When the route has a path parameter", "When the response is JSON"], "One extractor keeps the rule in one place and makes the handlers shorter and consistent.", 2),
            ("What should a business-rule violation return?", "422 Unprocessable Entity", ["415 Unsupported Media Type", "301 Moved Permanently", "503 Service Unavailable"], "The request is syntactically valid and semantically rejected, which is the 422 case.", 3),
            ("What does a 413 response mean?", "The body exceeds the configured limit", ["The route is gone", "The method is wrong", "The JSON has a syntax error"], "axum applies a default body limit, and exceeding it is rejected before your handler runs.", 0),
        ],
    },
    {
        "title": "Testing the router",
        "description": "Call the app as a tower service in a test and assert status and JSON.",
        "reading": [
            "A Router implements tower::Service, so a test can call it directly with oneshot and a Request. No port is opened and the whole stack runs in the test process.",
            "The response body is a stream: collect it with http_body_util::BodyExt, then compare the status and the parsed JSON. For stateful tests, build the app with a test pool and a helper that returns it.",
        ],
        "why": "Router tests run in milliseconds and catch the two mistakes that matter: a route that is not mounted and a response shape the client cannot parse.",
        "use_cases": [
            ("Contract tests", "Assert 201 with the Location header for a creation route."),
            ("Error mapping", "Assert that the error enum produces the documented status and body."),
        ],
        "sections": [
            (
                "A request in a test",
                "oneshot consumes the router, which is fine for one request per test.",
                '''use tower::ServiceExt;
use http_body_util::BodyExt;

#[tokio::test]
async fn missing_item_is_404() {
    let app = test_app().await;
    let res = app
        .oneshot(Request::builder().uri("/items/99").body(Body::empty()).unwrap())
        .await.unwrap();

    assert_eq!(res.status(), StatusCode::NOT_FOUND);
}''',
                "test missing_item_is_404 ... ok",
            ),
            (
                "Asserting the JSON body",
                "The body stream is collected into bytes and parsed.",
                '''let res = app.oneshot(req).await.unwrap();
let bytes = res.into_body().collect().await.unwrap().to_bytes();
let body: serde_json::Value = serde_json::from_slice(&bytes).unwrap();
assert_eq!(body["id"], 7);''',
                "The assertion names the exact field instead of the whole string",
            ),
        ],
        "mistakes": [
            (
                "Testing only the handler function",
                "Extractors, routing and the error mapping are skipped, which is where most bugs live.",
                "Send a Request through the router so the real pipeline runs.",
            ),
            (
                "Starting a server on a fixed port in tests",
                "Parallel tests fight for the port and the suite becomes flaky in CI.",
                "Use oneshot on the router, or bind to port 0 when a real socket is required.",
            ),
        ],
        "challenge": (
            "Why does the test fail to compile?",
            "The test calls app.oneshot(...) and the compiler says the service is moved. How is a second request made?",
            "oneshot consumes the value.",
            "Build the app again for each request, or clone the router before the first call.",
        ),
        "key_points": [
            "A Router is a tower service and can be called directly.",
            "oneshot sends one request without a socket.",
            "The body is a stream and must be collected.",
            "Assert the status and the parsed JSON.",
            "Building the app per test keeps the state isolated.",
        ],
        "questions": [
            ("What does Router::oneshot do?", "Sends one request through the router in-process", ["Opens a TCP connection", "Starts a background server", "Calls the handler directly"], "oneshot is a tower method that drives the service once with the given request.", 0),
            ("Why is the response body not a string already?", "It is a stream of frames that must be collected", ["axum compresses it", "It is encrypted", "Only the status is available"], "Collecting the body with BodyExt reads all the frames into bytes.", 1),
            ("What does the test prove that a handler unit test does not?", "Routing, extraction and error mapping together", ["The handler logic alone", "The database schema", "The build configuration"], "The request goes through the router, so a missing route or a wrong status is caught.", 2),
            ("Why avoid a fixed port in tests?", "Parallel tests collide and CI becomes flaky", ["Ports are not allowed in tests", "axum cannot bind twice", "The router needs TLS"], "Binding to an ephemeral port or avoiding the socket entirely removes the shared resource.", 3),
            ("What does a Clone on the router allow?", "Sending several requests in one test", ["Sharing the state across processes", "Skipping the layers", "Caching responses"], "A cloned router handles another request, which oneshot consumption otherwise prevents.", 1),
            ("How do you assert a header?", "Read it from the response with the typed header name", ["Parse the body", "Check the request", "Read the router config"], "Response headers are available on the response object before the body is consumed.", 2),
            ("Which test database keeps tests independent?", "A fresh pool per test, often an in-memory or templated database", ["The production database", "A shared file committed to git", "A single global pool"], "Fresh state per test removes ordering effects and makes a failure reproducible.", 3),
            ("What should a creation route test assert?", "201, a Location header and the parsed body", ["Only the status", "Only the body", "The server logs"], "The three together are the contract the client relies on.", 0),
        ],
    },
    {
        "title": "Shutdown and observability",
        "description": "Log every request, stop cleanly and give the orchestrator a signal it can trust.",
        "reading": [
            "tracing_subscriber builds the subscriber, and TraceLayer emits a span per request with method, path, status and latency. A request id in a header or an extension ties the logs of one client call together.",
            "axum::serve(...).with_graceful_shutdown(signal) stops accepting connections and waits for in-flight requests. A health route and a timeout layer complete the operational basics.",
        ],
        "why": "A service that cannot be observed and cannot stop cleanly is a service that drops requests on every deploy. Both are a few lines in axum, so there is no reason to skip them.",
        "use_cases": [
            ("Kubernetes", "SIGTERM triggers a graceful shutdown while readiness drains traffic."),
            ("Debugging", "A request id links the access log to the database error."),
        ],
        "sections": [
            (
                "Tracing and a timeout",
                "The subscriber is initialised once; the layers wrap every route.",
                '''tracing_subscriber::fmt()
    .with_env_filter(EnvFilter::from_default_env())
    .init();

let app = Router::new()
    .route("/health", get(|| async { StatusCode::OK }))
    .layer(TraceLayer::new_for_http())
    .layer(TimeoutLayer::new(Duration::from_secs(10)));''',
                "INFO request{method=GET path=/items status=200 latency=12ms}",
            ),
            (
                "Graceful shutdown",
                "The future resolves on SIGTERM and the server drains.",
                '''let listener = tokio::net::TcpListener::bind("0.0.0.0:3000").await?;
axum::serve(listener, app)
    .with_graceful_shutdown(async {
        tokio::signal::ctrl_c().await.ok();
    })
    .await?;''',
                "Ctrl+C -> no new connections, in-flight requests finish, process exits",
            ),
        ],
        "mistakes": [
            (
                "Logging the body of every request",
                "Bodies hold tokens and personal data, and logging them is a compliance problem.",
                "Log method, path, status and latency, and redact sensitive headers.",
            ),
            (
                "Exiting immediately on SIGTERM",
                "In-flight requests are cut off and clients see connection resets during a deploy.",
                "Use with_graceful_shutdown and give the orchestrator a grace period.",
            ),
        ],
        "challenge": (
            "Why do deploys show 502s?",
            "Every rolling deploy produces a few 502 responses from the old pod. What are the two likely causes?",
            "Traffic and shutdown.",
            "Readiness is not drained before SIGTERM, and the process exits without waiting for in-flight requests.",
        ),
        "key_points": [
            "tracing_subscriber is initialised once at startup.",
            "TraceLayer logs method, path, status and latency.",
            "A request id links logs across services.",
            "with_graceful_shutdown drains in-flight requests.",
            "Never log request bodies with credentials.",
        ],
        "questions": [
            ("What does TraceLayer::new_for_http emit?", "A span per request with method, path, status and latency", ["A database query log", "The response body", "A metrics dashboard"], "The layer instruments the request lifecycle, which is the base for access logs and latency analysis.", 0),
            ("What does with_graceful_shutdown do?", "Stops accepting connections and waits for in-flight requests", ["Kills the process at once", "Restarts the server", "Closes the database pool immediately"], "The server drains, so a deploy does not cut a response in half.", 1),
            ("Why not log request bodies?", "They contain credentials and personal data", ["They are too large for the terminal", "tracing cannot log strings", "It slows the router"], "Logs are copied, shipped and retained, so sensitive payloads must never reach them.", 2),
            ("What is the purpose of a request id?", "It correlates the logs of one client request", ["It authenticates the user", "It caches the response", "It routes the request"], "A header or extension id is attached to every log line, so the sequence is reconstructable.", 3),
            ("What does a timeout layer do when it fires?", "Returns a timeout response and cancels the handler future", ["Retries the request", "Logs and continues waiting", "Closes the server"], "The future is dropped, so the handler must be cancellation-safe for that to be correct.", 1),
            ("Which endpoint should an orchestrator poll for liveness?", "A cheap route that proves the process responds", ["A route that queries the database", "The slowest business endpoint", "A route that writes a row"], "Liveness is about the process, so it must not depend on a downstream service.", 2),
            ("Why must a cancelled handler be cancellation-safe?", "A future can be dropped between await points", ["Cancellation panics by default", "tokio re-runs the handler", "The body is lost"], "Dropping the future leaves any half-done work as it is, so cleanup must not rely on the tail of the function.", 3),
            ("How is the logging filter configured from the environment?", "EnvFilter::from_default_env with RUST_LOG", ["A feature flag in Cargo.toml", "A constant in main", "The port number"], "RUST_LOG sets the level per crate without a rebuild, which is what makes production debugging possible.", 0),
        ],
    },
]
