"""Conteudo do track Flask (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Routes and views",
        "description": "Register a URL rule, read the request and answer with the right status.",
        "reading": [
            "A Flask app is a WSGI callable built from decorators. @app.route maps a URL rule to a view function, and the value the function returns becomes the response body.",
            "The request is a context-local proxy: inside a view, request.args, request.form and request.get_json() describe what arrived, while url_for builds URLs from endpoint names instead of hard-coded paths.",
        ],
        "why": "Routing is the front door of every web app: get the rule, the method and the status right and the rest of the code has a predictable shape to build on.",
        "use_cases": [
            ("JSON endpoints", "A view that returns a dict is serialised to JSON, which is enough for a small API."),
            ("Server-rendered pages", "A view gathers data and hands it to a template, which writes the HTML."),
        ],
        "sections": [
            (
                "A rule with a path parameter",
                "The angle brackets capture the segment and pass it as a keyword argument of the view.",
                "@app.get(\"/items/<int:item_id>\")\ndef read_item(item_id):\n    item = repo.get(item_id)\n    if item is None:\n        abort(404)\n    return {\"id\": item.id, \"name\": item.name}",
                "GET /items/7  ->  200 {\"id\": 7, \"name\": \"x\"}\nGET /items/99 ->  404",
            ),
            (
                "Query parameters and url_for",
                "Values after the question mark live in request.args; url_for keeps links correct when the rule changes.",
                "@app.get(\"/items\")\ndef list_items():\n    page = request.args.get(\"page\", 1, type=int)\n    return {\"page\": page, \"next\": url_for(\"list_items\", page=page + 1)}",
                "GET /items?page=2  ->  {\"page\": 2, \"next\": \"/items?page=3\"}",
            ),
        ],
        "mistakes": [
            (
                "Returning a bare dict and expecting JSON to be negotiated",
                "Flask serialises a dict to JSON only because it is treated as a JSON response, which surprises clients that ask for HTML.",
                "Return jsonify(...) for an API and render_template(...) for a page, so the intent is explicit.",
            ),
            (
                "Hard-coding paths in redirects and templates",
                "The link breaks the day the rule changes or the app is mounted under a prefix.",
                "Build every URL with url_for, which reads the rule from the map.",
            ),
        ],
        "challenge": (
            "404 or 405?",
            "A rule exists for /items but only as @app.post. What does GET /items return, and why?",
            "The URL matches; the method does not.",
            "405 Method Not Allowed, because Werkzeug matched the rule and rejected the method, and it even sends an Allow header.",
        ),
        "key_points": [
            "A view function returns the body, or a body/status/headers tuple.",
            "Path segments become view arguments through the rule.",
            "request.args, request.form and get_json() read the three input sources.",
            "url_for builds URLs from endpoint names.",
            "abort() stops the view with the matching HTTP error.",
        ],
        "questions": [
            ("What becomes the HTTP response body when a view returns a dict?", "A JSON body produced by Flask's JSON handling", ["A rendered template", "Nothing, the dict is discarded", "An HTML table of the keys"], "Flask converts a returned dict into a JSON response, which is why small APIs need no serialiser of their own.", 0),
            ("How do you read the page query parameter with a default of 1?", "request.args.get(\"page\", 1)", ["request.form[\"page\"]", "request.query.get(\"page\")", "request.params[\"page\"]"], "Query strings are in request.args, and get() accepts a default and an optional type converter.", 1),
            ("What does @app.get(\"/items\") restrict?", "The rule answers GET requests only", ["The route returns JSON only", "The route is read-only in the database", "The route skips authentication"], "Method-specific decorators register the rule with that method, so other methods get a 405.", 2),
            ("Why prefer url_for(\"list_items\") over \"/items\"?", "The URL follows the rule if it changes", ["It is shorter to type", "It escapes HTML", "It adds a cache header"], "url_for resolves the endpoint through the URL map, so a renamed rule or a mount prefix does not break links.", 3),
            ("What does abort(404) do inside a view?", "Stops the view and returns a 404 response", ["Returns None to the client", "Redirects to the home page", "Logs the request and continues"], "abort raises an HTTPException that Flask turns into the matching error response, skipping the rest of the view.", 1),
            ("Which object gives access to the incoming request inside a view?", "The request proxy for the current request", ["A global dict shared by all requests", "The app.config object", "The response object"], "request is bound to the current request context, so it is only valid while a request is being handled.", 2),
            ("What does the <int:item_id> converter guarantee?", "The segment must parse as an integer or the rule does not match", ["The view receives a string", "The value is checked against the database", "The route accepts any text"], "Converters validate and convert the segment, so a non-numeric value simply does not match the rule.", 3),
            ("Why does GET on a POST-only rule return 405 instead of 404?", "The path exists but not for that method", ["Flask caches the error", "The rule has a typo", "The client sent no body"], "Werkzeug distinguishes an unknown path (404) from a known path with a wrong method (405) and advertises the allowed methods.", 0),
        ],
    },
    {
        "title": "Templates and Jinja",
        "description": "Render HTML with inheritance, autoescaping and the filters that keep markup safe.",
        "reading": [
            "render_template loads a file from the templates folder and evaluates Jinja with the context you pass. Jinja is not Python in disguise: it has expressions, filters and blocks, and no statements beyond control flow.",
            "Autoescaping is on for .html templates, so variables are HTML-escaped unless marked safe. Inheritance through extends and block keeps the layout in one file and the page content in another.",
        ],
        "why": "Most Flask apps still render HTML. Understanding escaping and inheritance is what separates a template that is safe and maintainable from one that leaks user markup or repeats the layout in every file.",
        "use_cases": [
            ("Shared layout", "base.html holds the navigation and each page fills the content block."),
            ("Formatting values", "Filters turn dates, money and lists into readable text without a helper module."),
        ],
        "sections": [
            (
                "Inheritance in two files",
                "The child declares which blocks it fills; everything else comes from the parent.",
                "<!-- base.html -->\n<html><body>\n{% block content %}{% endblock %}\n</body></html>\n\n<!-- items.html -->\n{% extends \"base.html\" %}\n{% block content %}\n<ul>{% for item in items %}<li>{{ item.name }}</li>{% endfor %}</ul>\n{% endblock %}",
                "items.html renders the base layout with the list inside content",
            ),
            (
                "Escaping and filters",
                "A variable is escaped; the safe filter opts out and must only be used on trusted HTML.",
                "{{ user_comment }}          {# escaped #}\n{{ user_comment|safe }}     {# raw HTML, dangerous #}\n{{ total|round(2) }}        {# 12.35 #}",
                "&lt;b&gt;hi&lt;/b&gt;  vs  <b>hi</b>",
            ),
        ],
        "mistakes": [
            (
                "Disabling autoescaping for convenience",
                "Any user-controlled value then becomes script, which is a stored XSS waiting to happen.",
                "Keep autoescaping on and pass pre-built HTML through Markup only after sanitising it.",
            ),
            (
                "Doing queries inside the template",
                "Templates get harder to test and a slow query hides inside the view layer.",
                "Prepare the data in the view and pass a plain structure to render_template.",
            ),
        ],
        "challenge": (
            "Which value is escaped?",
            "A view passes comment='<b>hi</b>' and template uses {{ comment }}. What HTML reaches the browser?",
            "Autoescaping is enabled for .html by default.",
            "&lt;b&gt;hi&lt;/b&gt; - the tags are shown as text, not interpreted.",
        ),
        "key_points": [
            "render_template loads files from the templates folder.",
            "extends and block share the layout between pages.",
            "Autoescaping is on for .html templates.",
            "|safe bypasses escaping and needs trusted input.",
            "Filters format values without extra Python code.",
        ],
        "questions": [
            ("Where does render_template search for files by default?", "The templates folder next to the app package", ["The static folder", "The current working directory", "The instance folder"], "Flask configures the Jinja loader with a templates folder beside the app module, and the loader can be customised.", 0),
            ("What does {% extends \"base.html\" %} do?", "Makes the current template fill the blocks of base.html", ["Copies base.html into the page", "Imports a macro", "Includes a partial at that point"], "extends sets up inheritance: the parent renders and the child only supplies the blocks it overrides.", 1),
            ("What happens to a variable containing <b>hi</b> in an HTML template?", "It is printed as escaped text", ["It becomes bold", "It is removed", "It raises a template error"], "Jinja escapes the value because autoescaping is on, so the tags render as visible text.", 2),
            ("When is the safe filter acceptable?", "Only on HTML you generated or sanitised yourself", ["On any user comment", "On every variable to speed up rendering", "Never, because it does not exist"], "safe marks a value as trusted markup; using it on user input turns the template into an XSS vector.", 3),
            ("How does a template iterate a list?", "{% for item in items %} ... {% endfor %}", ["{{ for item in items }}", "{% loop items %}", "{% each items as item %}"], "Control flow in Jinja uses statement blocks with percent signs, while double braces only output values.", 1),
            ("Why keep queries out of templates?", "Templates should only format data that the view prepared", ["Jinja cannot call Python functions", "Queries are slower in HTML", "Flask forbids it at startup"], "A template that fetches data is untestable and hides latency; the view owns the data loading.", 2),
            ("What does the static folder usually hold?", "CSS, JavaScript and images referenced by the pages", ["Templates", "Database migrations", "Python modules"], "Static files are served under /static, and url_for('static', filename=...) builds their URLs.", 3),
            ("Which filter renders a number with two decimals?", "{{ total|round(2) }}", ["{{ total|int(2) }}", "{{ total|float }}", "{{ total|format(2) }}"], "round takes the number of decimal places, and many other filters such as length and join work the same way.", 0),
        ],
    },
    {
        "title": "Sessions, config and errors",
        "description": "Keep per-user state, load configuration per environment and answer failures cleanly.",
        "reading": [
            "Flask's session is a signed cookie: the data travels to the client and comes back, protected by SECRET_KEY. That makes it great for a user id and terrible for secrets or large objects.",
            "Configuration is a mapping on the app, filled from a class, a file or environment variables. Error handlers and flash messages turn failures and one-off notices into a consistent experience.",
        ],
        "why": "A wrong SECRET_KEY silently invalidates every session, and an unhandled exception shows a stack trace to the user. Config and error handling are the difference between a demo and something you can deploy.",
        "use_cases": [
            ("Login state", "The session stores the user id, and every request reads it to build the current user."),
            ("Flashed notices", "After a redirect, flash() shows a message once on the next page."),
        ],
        "sections": [
            (
                "Writing and reading the session",
                "Values must be JSON-serialisable; the cookie is signed, not encrypted.",
                "app.secret_key = os.environ[\"SECRET_KEY\"]\n\n@app.post(\"/login\")\ndef login():\n    session[\"user_id\"] = authenticate(request.form)\n    return redirect(url_for(\"index\"))",
                "Set-Cookie: session=eyJ1c2VyX2lkIjo3fQ...; HttpOnly; Path=/",
            ),
            (
                "A JSON error handler",
                "Handlers can return a different shape for APIs while keeping the status code.",
                "@app.errorhandler(404)\ndef not_found(error):\n    if request.path.startswith(\"/api\"):\n        return {\"error\": \"not found\"}, 404\n    return render_template(\"404.html\"), 404",
                "GET /api/items/99  ->  404 {\"error\": \"not found\"}",
            ),
        ],
        "mistakes": [
            (
                "Storing secrets or large objects in the session",
                "The cookie is signed but readable, and it travels on every request.",
                "Keep a user id in the session and put the data in the database or a server-side store.",
            ),
            (
                "Loading SECRET_KEY from a committed default",
                "A shared key lets anyone forge a session cookie for any user.",
                "Read the key from the environment and fail fast at startup when it is missing.",
            ),
        ],
        "challenge": (
            "Why do all users get logged out?",
            "After a deploy, every session stops working although the login code did not change. What is the first thing to check?",
            "The cookie is signed with a key.",
            "SECRET_KEY changed (or is generated per process), so the existing signatures no longer verify.",
        ),
        "key_points": [
            "The session is a signed cookie, not encrypted storage.",
            "SECRET_KEY must be stable and secret.",
            "Configuration is a mapping that can come from the environment.",
            "Error handlers return a response plus the status code.",
            "flash shows a message once, usually after a redirect.",
        ],
        "questions": [
            ("What protects the session cookie from tampering?", "A signature made with SECRET_KEY", ["Encryption with the user password", "The browser same-origin policy", "An expiry timestamp"], "Flask signs the cookie; changing its contents invalidates the signature, but anyone who knows the key can forge one.", 0),
            ("Why does changing SECRET_KEY log everyone out?", "Existing cookies no longer verify", ["Sessions are deleted from the database", "The cookie name changes", "Flask clears the session on startup"], "The signature depends on the key, so a new key rejects every cookie signed with the old one.", 1),
            ("Is the session content readable by the client?", "Yes - it is signed but not encrypted", ["No, it is encrypted server-side", "Only if the user is logged in", "Only over HTTPS"], "Base64 JSON is visible in the cookie; signing proves it was not modified, not that it is secret.", 2),
            ("What is the right place for a large cart object?", "The database or a server-side store, with an id in the session", ["The session cookie", "A query string parameter", "A global variable"], "Cookies have size limits and travel on every request, so only a reference belongs there.", 3),
            ("What does an errorhandler return?", "A response body and, usually with a tuple, the status code", ["A string that Flask wraps in 500", "A plain dict that skips the error", "An exception to re-raise"], "The handler produces the response for that error; returning the tuple keeps the status explicit.", 1),
            ("Which config pattern reads values per environment?", "Classes or environment variables loaded into app.config", ["Editing source before each deploy", "A JSON blob in every view", "Hard-coded constants in the model"], "Config classes plus from_envvar or from_prefixed_env keep deploy differences out of the code.", 2),
            ("What does flash(\"Saved\") do?", "Stores a message that the next rendered page shows once", ["Prints to the console", "Writes to the session permanently", "Returns a 201 response"], "Flashed messages live in the session until they are consumed by get_flashed_messages in a template.", 3),
            ("Why fail at startup when SECRET_KEY is missing?", "A random per-process key would invalidate sessions on every restart", ["Flask refuses to run without it anyway", "It speeds up imports", "It disables HTTPS"], "A silent default creates a bug that only appears after a deploy, so the app should refuse to start.", 0),
        ],
    },
    {
        "title": "Blueprints and the app factory",
        "description": "Split a growing app into modules and build it with create_app.",
        "reading": [
            "A Blueprint is a set of routes, templates and handlers registered later on an app. It carries a name and a url_prefix, and it lets a feature live in its own module without importing the app.",
            "The app factory (create_app) builds and configures an app per call. It removes circular imports, makes tests create isolated apps and gives extensions a place to be initialised with init_app.",
        ],
        "why": "Any Flask project outgrows one file. Blueprints and the factory are the two patterns that keep imports acyclic and let tests and deployments configure the same code differently.",
        "use_cases": [
            ("Feature modules", "A shop blueprint owns /shop routes, templates and error pages."),
            ("Test isolation", "Each test builds a fresh app with a temporary database and its own config."),
        ],
        "sections": [
            (
                "A blueprint with a prefix",
                "Routes inside the blueprint are relative; the prefix is applied at registration.",
                "bp = Blueprint(\"shop\", __name__, url_prefix=\"/shop\")\n\n@bp.get(\"/cart\")\ndef cart():\n    return render_template(\"shop/cart.html\")\n\n# app.py\napp.register_blueprint(bp)",
                "GET /shop/cart -> the cart page",
            ),
            (
                "The factory",
                "The app is created inside a function, so tests and commands can build it with different settings.",
                "def create_app(config=None):\n    app = Flask(__name__)\n    app.config.from_object(config or \"config.Prod\")\n    db.init_app(app)\n    app.register_blueprint(shop_bp)\n    return app",
                "create_app(\"config.Test\") returns an isolated test app",
            ),
        ],
        "mistakes": [
            (
                "Importing the app object inside the blueprint",
                "That circular import only works by accident and breaks as soon as the factory runs twice.",
                "Import current_app inside the request, or pass what you need from the factory.",
            ),
            (
                "Registering the same blueprint twice",
                "Flask raises an error about the duplicate name, and endpoints would collide anyway.",
                "Register each blueprint once, in create_app, with its unique name.",
            ),
        ],
        "challenge": (
            "Where does url_prefix go?",
            "Two blueprints both define @bp.get(\"/\"). How do they avoid colliding, and what do the final URLs look like?",
            "The prefix is part of the blueprint, not the rule.",
            "Each blueprint gets its own url_prefix, such as /shop and /admin, so the final URLs differ even though both rules are \"/\".",
        ),
        "key_points": [
            "A Blueprint groups routes to register later.",
            "url_prefix keeps feature URLs in one place.",
            "create_app builds a fresh app per call.",
            "Extensions use init_app inside the factory.",
            "current_app replaces the imported app object.",
        ],
        "questions": [
            ("What is a Blueprint in Flask?", "A group of routes and handlers registered on an app later", ["A second Flask app", "A template folder", "A database migration"], "It is a deferred registration object: routes are declared against it and attached when the app registers it.", 0),
            ("Why use an app factory?", "It avoids circular imports and lets tests build isolated apps", ["It makes Flask multi-threaded", "It removes the need for routes", "It speeds up template loading"], "The factory defers app creation, so modules can import blueprints without importing a half-built app.", 1),
            ("Where is a blueprint's url_prefix applied?", "When the blueprint is registered on the app", ["In every route decorator", "At import time of the module", "In the WSGI server config"], "The prefix is an argument of the blueprint or of register_blueprint, so the routes stay relative.", 2),
            ("How does an extension such as a database library get the app?", "Through init_app called inside create_app", ["By importing the app global", "By reading an environment variable", "Through app.config only"], "init_app is the modern extension pattern: the object exists at import time and is bound to each app in the factory.", 3),
            ("What replaces `from app import app` inside a blueprint?", "current_app, imported from flask", ["A module-level copy of app", "The request object", "A global config dict"], "current_app is a proxy to the app handling the current request, so no circular import is needed.", 1),
            ("What happens if two blueprints use the same name?", "Registration fails because endpoint names would collide", ["The second one silently replaces the first", "Flask renames it automatically", "Both work under different prefixes"], "The blueprint name prefixes its endpoints, so duplicates are rejected instead of shadowing routes.", 2),
            ("How do you register a blueprint at /admin?", "app.register_blueprint(bp, url_prefix=\"/admin\")", ["bp.url = \"/admin\"", "app.add_url_rule(bp)", "Blueprint(\"bp\", prefix=\"/admin\") only"], "register_blueprint accepts the prefix, and the blueprint itself can also declare a default one.", 3),
            ("What is the practical benefit of the factory for tests?", "Each test can build an app with test configuration and a fresh database", ["Tests share the production app", "Tests no longer need a client", "Templates are cached between tests"], "The factory plus a config object gives every test an isolated app, which is what makes the suite reliable.", 0),
        ],
    },
    {
        "title": "Testing and the request context",
        "description": "Drive the app with test_client, fake the database and assert status and body.",
        "reading": [
            "Flask ships a test client: client.get and client.post call the WSGI app in-process, with cookies and sessions handled for you. No server and no port are involved.",
            "Some code needs a request or app context outside a view, such as a CLI command or a unit test of a helper that uses current_app. app.test_request_context and app.app_context push those contexts explicitly.",
        ],
        "why": "Tests are the only cheap way to know a redirect, a flashed message and a 404 still behave after a refactor, and the test client makes every one of them a two-line check.",
        "use_cases": [
            ("Route tests", "Post a login form and assert the redirect and the session cookie."),
            ("Helper tests", "Push an app context to read configuration without starting a server."),
        ],
        "sections": [
            (
                "A route test",
                "The client follows the real routing, view and template pipeline.",
                "def test_login_redirects(client):\n    r = client.post(\"/login\", data={\"user\": \"ana\", \"pw\": \"x\"})\n    assert r.status_code == 302\n    assert r.headers[\"Location\"].endswith(\"/\")",
                "1 passed",
            ),
            (
                "An explicit app context",
                "Code that reads current_app outside a request needs the context pushed.",
                "def test_config_reads_env(app):\n    with app.app_context():\n        assert current_app.config[\"ENV\"] == \"test\"",
                "1 passed",
            ),
        ],
        "mistakes": [
            (
                "Testing with the production database",
                "The suite writes real rows and fails on a machine with data or without network.",
                "Point the test config at SQLite in a temp file or an in-memory database and create the schema per test.",
            ),
            (
                "Asserting only the status code",
                "A 200 with an error page or the wrong user passes the test.",
                "Assert the body or the redirect target as well, which is what the user actually sees.",
            ),
        ],
        "challenge": (
            "Why does current_app fail outside a view?",
            "A helper uses current_app.config and raises RuntimeError: Working outside of application context. What is missing?",
            "The proxy needs a context to point at.",
            "An application context: wrap the call in `with app.app_context():` so current_app has an app to resolve.",
        ),
        "key_points": [
            "test_client drives the app in-process.",
            "The test config isolates the database and enables TESTING.",
            "Sessions and cookies work through the client.",
            "app_context is needed for current_app outside a request.",
            "Assert the body and redirect, not just 200.",
        ],
        "questions": [
            ("What does app.test_client() avoid?", "Opening a real network port", ["Compiling templates", "Running the view function", "Reading the config"], "The client calls the WSGI app directly, so the whole pipeline runs without a server process.", 0),
            ("Why set TESTING in the config?", "It surfaces errors instead of rendering an error page", ["It disables routing", "It turns on caching", "It removes the need for a secret key"], "With TESTING the exception propagates to the test, so a failure shows a traceback rather than a 500 page.", 1),
            ("What does a 302 response from a login test mean?", "The view redirected, usually to the next page", ["The login failed", "The session expired", "The database is missing"], "A 302 is the redirect after a successful form post; the Location header names the target.", 2),
            ("When do you need app.app_context()?", "When code using current_app runs outside a request", ["Before every client.get", "Only in production", "When the app has blueprints"], "The proxies resolve through contexts; a CLI command or helper test must push one explicitly.", 3),
            ("Why use a temporary database in tests?", "So tests do not depend on or modify real data", ["Because SQLite is faster than Postgres", "Because Flask cannot use Postgres in tests", "So migrations can be skipped"], "Isolation makes the suite repeatable on any machine and prevents destructive mistakes.", 1),
            ("What should a test assert besides the status code?", "The body or the redirect target", ["The server uptime", "The number of templates", "The Python version"], "Status alone passes on the wrong page; the body or Location proves the behaviour.", 2),
            ("How do you keep the client's session between requests in a test?", "The same client object keeps cookies", ["Pass the cookie by hand each time", "Set session.permanent", "Use a new client per request"], "The client is cookie-aware, so a login request followed by another request stays logged in.", 3),
            ("Which failure does a temp-database fixture prevent?", "A test that passes locally and fails in CI because of leftover rows", ["A template syntax error", "A typo in a route", "A missing dependency"], "Leftover state is the classic flaky test cause; a fresh schema per test removes it.", 0),
        ],
    },
]
