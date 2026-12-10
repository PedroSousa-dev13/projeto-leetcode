"""Conteudo do track FastAPI (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Endpoints and Pydantic",
        "description": "Declare a route with a typed signature and let Pydantic validate the input.",
        "reading": [
            "A FastAPI route is a plain function decorated with @app.get or @app.post. The parameters of the signature are the contract: path, query, body and headers are all inferred from the types.",
            "Pydantic models describe the body. FastAPI validates the payload against the model, converts types and returns 422 with the field errors when something does not fit.",
        ],
        "why": "Typed signatures remove most manual parsing: the framework reads the annotation and decides where each value comes from, and Pydantic rejects bad payloads before your code runs.",
        "use_cases": [
            ("JSON APIs", "A model per request and response keeps the contract explicit and documented in /docs."),
            ("Form-ish input", "Query parameters with defaults cover filters and pagination without extra parsing."),
        ],
        "sections": [
            (
                "Path, query and body in one signature",
                "FastAPI separates the sources by type: a Pydantic model is the body, scalars are query or path.",
                "@app.get(\"/items/{item_id}\")\ndef read_item(item_id: int, q: str | None = None):\n    return {\"item_id\": item_id, \"q\": q}",
                "GET /items/7?q=abc  ->  {\"item_id\": 7, \"q\": \"abc\"}",
            ),
            (
                "Validating the body",
                "The model is the schema; validation errors come back as 422 with the offending field.",
                "class Item(BaseModel):\n    name: str\n    price: float = Field(gt=0)\n\n@app.post(\"/items\")\ndef create(item: Item):\n    return item",
                "POST {\"name\": \"x\", \"price\": -1}  ->  422 price: Input should be greater than 0",
            ),
        ],
        "mistakes": [
            (
                "Parsing the body by hand with request.json()",
                "The model already validates and converts; manual parsing loses the 422 report and the docs.",
                "Declare a Pydantic model parameter and read its fields.",
            ),
            (
                "Using a mutable default for a query parameter",
                "A list default is shared between requests and leaks state.",
                "Default to None (or use Query(default_factory=list)) and build the list inside the function.",
            ),
        ],
        "challenge": (
            "Where does item_id come from?",
            "In @app.get(\"/items/{item_id}\") with def read(item_id: int, limit: int = 10), which value is path and which is query?",
            "The path template names the path parameter; the rest are query parameters.",
            "item_id is the path parameter; limit is a query parameter with default 10.",
        ),
        "key_points": [
            "The signature is the request contract.",
            "Pydantic models validate and convert the body.",
            "Invalid input returns 422 with field errors.",
            "Field() adds constraints such as gt and max_length.",
            "The same types generate the /docs schema.",
        ],
        "questions": [
            ("How does FastAPI know a parameter is the request body?", "Its type is a Pydantic model", ["It is the first parameter", "Its name is body", "It has a default value"], "Model annotations are treated as the body; scalars in the path template are path parameters and the rest are query parameters.", 0),
            ("What status code does a validation error return by default?", "422 Unprocessable Entity", ["400 Bad Request", "404 Not Found", "500 Internal Server Error"], "FastAPI maps RequestValidationError to 422 and includes the list of field errors in the response body.", 1),
            ("What does Field(gt=0) on price do?", "Rejects values that are not greater than zero", ["Rounds the value", "Makes the field optional", "Stores it as a string"], "Field constraints are enforced by Pydantic before the handler runs, so the function only sees valid values.", 2),
            ("Which decorator declares a GET route?", "@app.get(\"/path\")", ["@app.route(\"/path\")", "@app.get_route(\"/path\")", "@route.get(\"/path\")"], "FastAPI uses method-named decorators: get, post, put, patch and delete.", 3),
            ("A parameter named q with no model type is what?", "A query parameter", ["The body", "A path parameter", "A header"], "FastAPI treats unannotated-as-model scalar parameters as query parameters and uses the default when absent.", 1),
            ("What happens when the body is not valid JSON?", "FastAPI returns 422 with a parse error", ["The handler receives an empty string", "The server crashes", "FastAPI retries the request"], "The body parser fails before validation and the error is reported through the same 422 path.", 2),
            ("How do you serve a response model different from the input model?", "Annotate the return type or use response_model", ["Return a dictionary with extra keys", "Use a second route", "Set a global flag"], "response_model (or the return annotation) filters and validates what leaves the endpoint, which also shapes the docs.", 3),
            ("Why is a Pydantic model better than a dict for the body?", "It validates, converts and documents the fields", ["It is faster to serialise at any size", "It avoids JSON entirely", "It skips the 422 path"], "The model is the single source for validation, type conversion and the generated OpenAPI schema.", 0),
        ],
    },
    {
        "title": "Dependencies, routers and async",
        "description": "Share logic with Depends, split the app with APIRouter and choose sync or async handlers.",
        "reading": [
            "Depends declares a callable that runs before the handler. Its result can be a database session, the current user or a settings object, and it composes with other dependencies.",
            "APIRouter groups routes with a prefix and tags; include_router plugs the group into the app. Overrides in tests replace a dependency without touching the code.",
        ],
        "why": "Dependencies are FastAPI's answer to middleware soup and globals: each route states what it needs, and tests can swap the provider for a fake without monkeypatching the world.",
        "use_cases": [
            ("Database session per request", "A dependency opens the session and closes it after the response."),
            ("Authenticated routes", "One dependency decodes the token and returns the current user; routes just ask for it."),
        ],
        "sections": [
            (
                "A dependency chain",
                "Dependencies can depend on other dependencies; FastAPI caches one instance per request.",
                "def get_db():\n    db = Session()\n    try:\n        yield db\n    finally:\n        db.close()\n\n@app.get(\"/items\")\ndef list_items(db: Session = Depends(get_db)):\n    return db.query(Item).all()",
                "One session created and closed per request",
            ),
            (
                "Router with a prefix",
                "The prefix and tags stay in one place; the app only includes the router.",
                "router = APIRouter(prefix=\"/items\", tags=[\"items\"])\n\n@router.get(\"\")\ndef list_items(): ...\n\napp.include_router(router)",
                "GET /items and the docs grouped under the items tag",
            ),
        ],
        "mistakes": [
            (
                "Calling the dependency instead of declaring it",
                "db: Session = get_db() executes once at import time and shares the session across requests.",
                "Use Depends(get_db) so FastAPI calls it per request.",
            ),
            (
                "Blocking work inside an async handler",
                "A blocking call freezes the event loop and every concurrent request waits.",
                "Use a sync def handler for blocking libraries, or run the call in a thread pool.",
            ),
        ],
        "challenge": (
            "Per-request or per-import?",
            "get_settings() reads environment variables. Should routes call it directly or through Depends, and why?",
            "Think about tests that change the environment.",
            "Through Depends: one cacheable call per request and overridable in tests with dependency_overrides.",
        ),
        "key_points": [
            "Depends runs before the handler and can yield a resource.",
            "Dependencies compose and are cached per request.",
            "APIRouter groups routes with a prefix and tags.",
            "Async handlers must not block the event loop.",
            "dependency_overrides is the test seam.",
        ],
        "questions": [
            ("What does Depends(get_db) do?", "Runs get_db and injects its result before the handler", ["Imports the module at startup", "Runs get_db once at import", "Skips the handler"], "Depends is evaluated per request, and a generator dependency runs its finally block after the response.", 0),
            ("How do you share routes under the /items prefix?", "Create an APIRouter with prefix=\"/items\" and include it", ["Rename every function", "Set a global PREFIX string", "Use a middleware"], "APIRouter keeps paths relative and the app includes the router once with its prefix and tags.", 1),
            ("Why must an async handler avoid blocking calls?", "They freeze the event loop and delay every concurrent request", ["They raise a syntax error", "They are ignored by FastAPI", "They always return 500"], "async def runs on the event loop; a blocking call stops all other coroutines until it returns.", 2),
            ("How do tests replace a dependency?", "app.dependency_overrides[get_db] = fake", ["Edit the source temporarily", "Set an environment variable", "Delete the route"], "dependency_overrides is checked before the real callable, so the fake is used without touching production code.", 3),
            ("What does a dependency that uses yield do after the response?", "Runs the code after yield, such as closing the session", ["Nothing - the generator is discarded", "Runs the handler again", "Raises StopIteration to the client"], "FastAPI resumes the generator after the request, which is the documented place for cleanup.", 1),
            ("Which parameter type receives the current user from a dependency?", "The return type of the dependency function", ["A string named user", "A header called Current-User", "A module global"], "The handler declares the parameter and Depends names the callable; the return type is whatever that callable returns.", 2),
            ("What is the difference between sync and async handlers in FastAPI?", "Sync handlers run in a thread pool; async handlers run on the event loop", ["Sync handlers are not supported", "Async handlers always run faster", "Sync handlers cannot use dependencies"], "FastAPI offloads sync def to a thread pool so blocking libraries are safe; async def must yield to the loop.", 3),
            ("Where should a router be included?", "Once, in the app factory or module that builds the app", ["In every route function", "In the dependency", "In the test only"], "include_router registers the routes once; including it twice duplicates paths.", 0),
        ],
    },
    {
        "title": "Errors and status codes",
        "description": "Answer with the right status, raise HTTPException and avoid leaking internals.",
        "reading": [
            "A REST API communicates through status codes: 200 for a result, 201 for a creation, 204 for no content, 404 when the resource is missing and 409 for a conflict.",
            "HTTPException carries a status code and a detail; FastAPI serialises it as JSON. Unhandled exceptions become 500 and must not expose stack traces to clients.",
        ],
        "why": "Clients branch on status codes, not on reading English messages. A wrong code turns a retryable problem into a permanent one, so the mapping is part of the contract.",
        "use_cases": [
            ("Create endpoints", "201 with a Location header tells the client where the new resource lives."),
            ("Validation of business rules", "409 for a duplicate email is clearer than a generic 400."),
        ],
        "sections": [
            (
                "Raising a not-found",
                "HTTPException stops the handler and returns the JSON detail with the chosen code.",
                "@app.get(\"/items/{item_id}\")\ndef read(item_id: int):\n    item = repo.get(item_id)\n    if item is None:\n        raise HTTPException(status_code=404, detail=\"Item not found\")\n    return item",
                "HTTP/1.1 404 Not Found\n{\"detail\": \"Item not found\"}",
            ),
            (
                "Choosing the creation code",
                "status_code on the decorator sets the success code; the body is still the response model.",
                "@app.post(\"/items\", status_code=201)\ndef create(item: Item):\n    return repo.add(item)",
                "HTTP/1.1 201 Created\n{\"name\": \"x\", \"price\": 3.0, ...}",
            ),
        ],
        "mistakes": [
            (
                "Returning 200 with an error message",
                "Clients and proxies treat it as success; retries and caching go wrong.",
                "Use the status code that matches the outcome and keep the detail for the message.",
            ),
            (
                "Exposing the exception text in 500 responses",
                "Internal paths, SQL and secrets can leak to the caller.",
                "Log the exception server-side and return a generic detail.",
            ),
        ],
        "challenge": (
            "Which code for a duplicate email?",
            "POST /users with an email that already exists: 400, 409 or 422?",
            "The payload is well formed; the conflict is with the current state.",
            "409 Conflict - 422 is for schema validation and 400 is too generic for a state conflict.",
        ),
        "key_points": [
            "Status codes are part of the API contract.",
            "HTTPException sets code and JSON detail.",
            "201 for creation, 204 for no body, 404 for missing.",
            "409 expresses a conflict with current state.",
            "Never return stack traces to clients.",
        ],
        "questions": [
            ("Which code means the resource was created?", "201 Created", ["200 OK", "204 No Content", "202 Accepted"], "201 signals creation and the response usually carries a Location header.", 0),
            ("What does HTTPException(404, detail=...) produce?", "A JSON response with the 404 code and the detail", ["A 500 error page", "An empty response", "A redirect to the docs"], "FastAPI catches HTTPException and serialises detail as JSON with the given status code.", 1),
            ("When is 204 the right answer?", "When the operation succeeded and there is no body to return", ["When the resource is missing", "When the input is invalid", "When the server is busy"], "204 explicitly means success with no content, common for DELETE.", 2),
            ("A duplicate email on POST /users is best expressed as which code?", "409 Conflict", ["400 Bad Request", "422 Unprocessable Entity", "500 Internal Server Error"], "The request is valid; it conflicts with existing state, which is exactly what 409 is for.", 3),
            ("What status does an unhandled exception become?", "500 Internal Server Error", ["400 Bad Request", "404 Not Found", "503 Service Unavailable"], "Unhandled errors are 500; the client should get a generic detail while the log keeps the trace.", 1),
            ("Which code fits a client that sends a malformed JSON body?", "422 Unprocessable Entity", ["201 Created", "301 Moved Permanently", "409 Conflict"], "The body fails validation/parsing, which FastAPI reports as 422 with the field errors.", 2),
            ("Why avoid returning 200 with {\"error\": ...}?", "Proxies and clients treat it as success and may cache or retry wrongly", ["JSON cannot hold an error key", "FastAPI rejects it at startup", "It always breaks the docs"], "Status codes drive retries, caching and monitoring; hiding an error in a 200 defeats all three.", 3),
            ("What does 404 mean in a REST API?", "The addressed resource does not exist", ["The client is not authenticated", "The method is not allowed", "The request body is invalid"], "404 is about the target resource; 401/403 cover identity and permission, 405 the method.", 0),
        ],
    },
    {
        "title": "Testing and startup",
        "description": "Test endpoints with TestClient, override dependencies and run startup work safely.",
        "reading": [
            "TestClient runs the ASGI app in-process: requests go through the same routing, validation and responses without opening a port.",
            "lifespan (or startup events) is where pools and clients are created and disposed. Tests can enter the client as a context manager to run that lifecycle.",
        ],
        "why": "An API without tests is a contract nobody checks. TestClient makes the real stack testable, so the 422, the 404 and the 201 are verified together.",
        "use_cases": [
            ("Regression tests", "Every bug becomes a request plus an assertion on status and body."),
            ("Contract tests", "The same tests run in CI and document the expected behaviour."),
        ],
        "sections": [
            (
                "A request in a test",
                "The client calls the app directly; no server process is needed.",
                "from fastapi.testclient import TestClient\n\nclient = TestClient(app)\n\ndef test_create_item():\n    r = client.post(\"/items\", json={\"name\": \"x\", \"price\": 3})\n    assert r.status_code == 201",
                "1 passed",
            ),
            (
                "Replacing a dependency",
                "The override returns a fake repository, so the test does not touch the database.",
                "app.dependency_overrides[get_db] = lambda: FakeDb()\nclient = TestClient(app)",
                "Requests hit FakeDb; the override is cleared in teardown",
            ),
        ],
        "mistakes": [
            (
                "Testing against a real external service",
                "The suite becomes slow and flaky and fails when the network fails.",
                "Override the dependency with a fake and keep the real call for a separate integration test.",
            ),
            (
                "Ignoring lifespan in tests",
                "Pools created at startup are missing, so the first request fails.",
                "Use `with TestClient(app) as client:` to run startup and shutdown.",
            ),
        ],
        "challenge": (
            "How do you test the 422?",
            "Write the request that proves a negative price is rejected and the status is 422.",
            "Send a payload that violates the Field constraint.",
            "client.post(\"/items\", json={\"name\": \"x\", \"price\": -1}).status_code == 422",
        ),
        "key_points": [
            "TestClient exercises the real ASGI stack in-process.",
            "dependency_overrides replaces providers in tests.",
            "The client as a context manager runs lifespan.",
            "Assert status code and body, not just 200.",
            "Keep integration tests separate from unit tests.",
        ],
        "questions": [
            ("What does TestClient avoid opening?", "A real network port", ["The Python interpreter", "The template engine", "The database driver"], "TestClient talks to the ASGI app in-process, so no server process or socket is needed.", 0),
            ("How is a dependency replaced in a test?", "app.dependency_overrides[dep] = fake", ["Editing the handler", "Setting an env var", "Deleting the route"], "The override table is consulted before the real dependency, and tests should clear it afterwards.", 1),
            ("Why use `with TestClient(app)` in a test?", "So lifespan startup and shutdown run", ["To enable HTTPS", "To skip validation", "To run the server in another process"], "Entering the context triggers startup and exit triggers shutdown, which is where pools are created and closed.", 2),
            ("What should a creation test assert first?", "The 201 status code", ["The response length", "The absence of headers", "The server uptime"], "The status is the contract; the body assertions come after it.", 3),
            ("How do you force a 422 in a test?", "Send a body that violates the model constraint", ["Call the route twice", "Send an empty header", "Restart the client"], "Constraints such as Field(gt=0) fail validation and produce the 422 response.", 1),
            ("Why keep integration tests separate?", "They are slower and depend on real services", ["They cannot use pytest", "They break FastAPI", "They never fail"], "Unit tests with fakes stay fast; integration tests prove the real wiring in a controlled environment.", 2),
            ("What does TestClient return from client.get(...)?", "A Response with status_code and json()", ["A raw socket", "A dictionary", "A server process"], "The response mirrors httpx: status_code, headers, text and json().", 3),
            ("Which is a good first regression test for a bug?", "The exact request that reproduced it, asserting the fixed response", ["A test of an unrelated route", "A screenshot", "A manual checklist"], "Encoding the reproduction keeps the bug from returning and documents the expected behaviour.", 0),
        ],
    },
    {
        "title": "Background tasks and streaming",
        "description": "Answer quickly and finish slow work afterwards, or stream a large response.",
        "reading": [
            "BackgroundTasks runs a callable after the response is sent. It is for best-effort work such as sending an email, not for work that must be retried reliably.",
            "StreamingResponse sends chunks as they are produced; it is the right tool for logs, large files and server-sent events. A slow generator holds the connection open.",
        ],
        "why": "Keeping a request open for a slow side effect ties up workers and hides failures. Knowing what belongs in the response, in a background task or in a queue is what keeps an API responsive.",
        "use_cases": [
            ("Welcome email", "The endpoint returns 202 and the email is sent after the response."),
            ("Large exports", "A StreamingResponse writes rows as they are generated instead of buffering the file."),
        ],
        "sections": [
            (
                "A background task",
                "The task runs after the response; the client does not wait for it.",
                "from fastapi import BackgroundTasks\n\n@app.post(\"/signup\", status_code=202)\ndef signup(email: str, tasks: BackgroundTasks):\n    tasks.add_task(send_welcome, email)\n    return {\"queued\": True}",
                "HTTP/1.1 202 Accepted\n{\"queued\": true}  (email sent after the response)",
            ),
            (
                "Streaming a response",
                "The generator yields chunks; the client starts receiving before the end.",
                "from fastapi.responses import StreamingResponse\n\ndef rows():\n    for row in query():\n        yield f\"{row}\\n\"\n\n@app.get(\"/export\")\ndef export():\n    return StreamingResponse(rows(), media_type=\"text/plain\")",
                "HTTP/1.1 200 OK\nContent-Type: text/plain (chunks arrive incrementally)",
            ),
        ],
        "mistakes": [
            (
                "Using BackgroundTasks for critical work",
                "If the process dies the task is lost; there is no retry or persistence.",
                "Use a real queue (Celery, RQ, a cloud queue) for work that must happen.",
            ),
            (
                "Streaming from a blocking generator",
                "It blocks the event loop between chunks and stalls other requests.",
                "Use an async generator or run the blocking source in a thread.",
            ),
        ],
        "challenge": (
            "Which one needs a queue?",
            "A welcome email and an invoice that must be issued exactly once: which can be a background task?",
            "One of them must survive a crash.",
            "The email can be best-effort; the invoice needs a durable queue with retries.",
        ),
        "key_points": [
            "BackgroundTasks runs after the response is sent.",
            "It is best-effort, not durable.",
            "StreamingResponse yields chunks to the client.",
            "Async generators keep the event loop free.",
            "Critical work belongs in a real queue.",
        ],
        "questions": [
            ("When does a BackgroundTasks task run?", "After the response has been sent", ["Before the handler", "At import time", "Only on error"], "FastAPI schedules the task after sending the response, so the client does not wait for it.", 0),
            ("What is BackgroundTasks not suited for?", "Work that must survive a crash or retry", ["Sending a welcome email", "Writing a log line", "Warming a cache"], "There is no persistence or retry: a dead process loses the task, so critical work needs a queue.", 1),
            ("What does StreamingResponse need?", "An iterator or async iterator of chunks", ["A complete string", "A file path", "A JSON model"], "The response iterates the source and writes each chunk, which is what makes the transfer incremental.", 2),
            ("Why is a blocking generator a problem when streaming?", "It blocks the event loop between chunks", ["It compresses the output", "It closes the connection", "It sends the chunks twice"], "The loop cannot serve other requests while the generator blocks; use async or offload the work.", 3),
            ("Which status code fits an accepted background job?", "202 Accepted", ["201 Created", "204 No Content", "304 Not Modified"], "202 says the request was accepted for processing, which matches a queued task.", 1),
            ("What happens to background tasks if the worker restarts?", "Unfinished tasks are lost", ["They resume automatically", "They are retried once", "They move to the database"], "BackgroundTasks lives in memory only; durability requires an external queue.", 2),
            ("What media type is right for server-sent events?", "text/event-stream", ["application/json", "text/html", "multipart/form-data"], "SSE uses text/event-stream and keeps the connection open while events are pushed.", 3),
            ("When should an endpoint return 202 instead of 200?", "When the work continues after the response", ["When the resource was created", "When the body is empty", "When the client is unauthenticated"], "202 communicates that processing is still in progress, which fits background work.", 0),
        ],
    },
]
