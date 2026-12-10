"""Conteudo do track Django (FW-2/FW-3).

Cinco modulos no formato de seis blocos. Ver tools/build-framework-modules.py.
"""

MODULES = [
    {
        "title": "Request to response",
        "description": "Follow one HTTP request through the URLconf, the view and the template.",
        "reading": [
            "Django calls its pattern MTV: Model (data), Template (HTML) and View (the function that decides what to answer). It is MVC with different names - Django's view is the controller.",
            "urls.py is the URLconf: a list of path() entries that map a URL pattern to a view function. Nothing else in the framework decides which code runs for a URL.",
            "A view receives the HttpRequest and returns an HttpResponse. render() is a shortcut that loads a template, fills it with a context dictionary and returns that HttpResponse for you.",
        ],
        "why": "Every Django request takes this road: URLconf, view, response. Understanding the order explains routing bugs, 404s and why a view never runs.",
        "use_cases": [
            ("Public pages", "A blog or a marketing site renders templates from data fetched in the view."),
            ("JSON APIs", "The same view can return JsonResponse and serve a mobile app or a frontend."),
        ],
        "sections": [
            (
                "From path to view",
                "The URLconf is a routing table. Django walks it in order and calls the first matching view, passing the captured segments as keyword arguments.",
                "from django.urls import path\nfrom . import views\n\nurlpatterns = [\n    path(\"articles/<int:pk>/\", views.detail),\n]",
                "GET /articles/42/  ->  views.detail(request, pk=42)",
            ),
            (
                "A view builds the response",
                "render() joins the template and the context. Returning a bare string is not enough: Django needs an HttpResponse object.",
                "from django.shortcuts import render\n\ndef detail(request, pk):\n    return render(request, \"articles/detail.html\", {\"pk\": pk})",
                "HTTP 200 OK\nContent-Type: text/html; charset=utf-8",
            ),
        ],
        "mistakes": [
            (
                "Forgetting the app in INSTALLED_APPS",
                "Django never loads the app's models, templates or admin registrations, so tables and pages seem to vanish.",
                "Add the app's AppConfig to INSTALLED_APPS in settings.py and restart the server.",
            ),
            (
                "Returning a string from a view",
                "A str is not an HttpResponse; Django raises TypeError instead of sending a page.",
                "Wrap it with HttpResponse(...) or use render() when there is a template.",
            ),
        ],
        "challenge": (
            "Which converter should match an article slug?",
            "The URL /articles/hello-world/ must reach detail(request, slug=\"hello-world\"). Write the path() entry and say why <int:pk> would fail.",
            "Slugs are lowercase letters, digits and hyphens - not integers.",
            "path(\"articles/<slug:slug>/\", views.detail) - <int:pk> only matches digits and would never match hello-world.",
        ),
        "key_points": [
            "The URLconf is the only routing table; order matters.",
            "A view receives an HttpRequest and must return an HttpResponse.",
            "Path converters validate and convert the captured segment.",
            "render() is a shortcut for template + context + HttpResponse.",
            "INSTALLED_APPS decides which apps Django actually loads.",
        ],
        "questions": [
            ("What is the job of urls.py (the URLconf)?", "Map URL patterns to the view that answers them", ["Store the database connection settings", "Define the HTML layout shared by all pages", "Compile the Python files before the server starts"], "The URLconf is only a routing table: for each incoming path Django finds the first matching pattern and calls the view attached to it.", 0),
            ("A view function must return what?", "An HttpResponse (or a subclass of it)", ["A dictionary with the data for the page", "A string with the HTML", "Nothing - Django reads the template by itself"], "A view always returns an HttpResponse object. A plain string is not enough; render() builds the HttpResponse for you.", 1),
            ("With path(\"articles/<int:pk>/\", views.detail), what does the view receive?", "The keyword argument pk already converted to int", ["The whole URL as a string", "pk as a string, because URL segments are always text", "A dictionary with every query parameter"], "The <int:pk> converter matches only digits and hands the view an int, so no manual casting is needed.", 2),
            ("Which shortcut loads a template, fills it with a context and returns an HttpResponse?", "render()", ["redirect()", "get_object_or_404()", "url()"], "render() combines template, context and response in one call; get_object_or_404 fetches data and redirect sends the browser elsewhere.", 3),
            ("What happens when no URL pattern matches a request?", "Django answers 404 Not Found", ["Django runs the first view anyway", "The server crashes with an exception", "Django returns the home page"], "The URLconf is walked in order; when nothing matches, Django raises Http404 and the response is 404, not a crash.", 1),
            ("Why must an app be listed in INSTALLED_APPS?", "So Django loads its models, templates and admin registrations", ["So the Python files are compiled faster", "So the database is created automatically", "So the URLconf is imported"], "Instance setup is driven by INSTALLED_APPS: an app absent from it is invisible to migrations, templates and the admin.", 2),
            ("Which path converter matches a slug such as hello-world?", "<slug:name>", ["<int:name>", "<str:name>", "<uuid:name>"], "The slug converter accepts letters, digits, hyphens and underscores; int only accepts digits and str would also swallow slashes.", 3),
            ("What is the difference between a project and an app in Django?", "A project holds settings and the URLconf; apps are reusable features inside it", ["They are two names for the same folder", "An app holds settings and a project is a single view", "A project is a template and an app is a model"], "The project is the site (settings, root URLconf, WSGI); apps are self-contained features that a project installs and reuses.", 0),
        ],
    },
    {
        "title": "Models, migrations and admin",
        "description": "Turn Python classes into tables, evolve the schema with migrations and get the admin for free.",
        "reading": [
            "A model is a Python class that describes a table: each field becomes a column and each instance a row. Django generates the SQL from it.",
            "Migrations are versioned instructions that move the database from one model definition to the next. makemigrations writes them; migrate applies them.",
            "The admin reads the models and gives you a CRUD interface without writing views. Registering a model is usually one line.",
        ],
        "why": "The ORM removes most hand-written SQL, but only if the model and the migrations agree. Reading the generated migration is how you avoid silent data loss.",
        "use_cases": [
            ("Content sites", "Editors manage articles and pages through the admin while the public site reads the same models."),
            ("Internal tools", "A small team gets a back office for users and orders without building a single form."),
        ],
        "sections": [
            (
                "A model with a relation",
                "ForeignKey stores the id of the related row and gives you the object through the relation.",
                "class Author(models.Model):\n    name = models.CharField(max_length=80)\n\nclass Article(models.Model):\n    title = models.CharField(max_length=120)\n    author = models.ForeignKey(Author, on_delete=models.CASCADE)",
                "article.author.name  ->  the related Author instance",
            ),
            (
                "Querying through the ORM",
                "QuerySet methods build SQL lazily; the query runs when the result is iterated.",
                "Article.objects.filter(author__name=\"Ada\").order_by(\"-id\")[:10]",
                "SELECT ... FROM article JOIN author ... WHERE author.name = 'Ada' ORDER BY id DESC LIMIT 10",
            ),
        ],
        "mistakes": [
            (
                "Editing models without migrating",
                "The code expects a column the database does not have, so queries fail at runtime.",
                "Run makemigrations then migrate; commit the migration file with the model change.",
            ),
            (
                "Using on_delete=models.CASCADE everywhere",
                "Deleting one parent silently deletes every child row, which is often not what the product wants.",
                "Choose PROTECT or SET_NULL where history must survive; decide per relation.",
            ),
        ],
        "challenge": (
            "What does the migration contain?",
            "You add a nullable published_at field to Article. What does makemigrations create and why is a default not required?",
            "Nullability decides whether existing rows need a value.",
            "An AddField operation with null=True - existing rows get NULL, so no default is needed.",
        ),
        "key_points": [
            "A model class describes a table and its columns.",
            "makemigrations writes the plan; migrate applies it.",
            "ForeignKey stores the related id and exposes the object.",
            "QuerySets are lazy and run when evaluated.",
            "The admin needs only a model registration to exist.",
        ],
        "questions": [
            ("What does makemigrations actually do?", "Write migration files that describe the model changes", ["Apply the changes to the database", "Delete and recreate the database", "Generate the admin pages"], "makemigrations only records the plan; migrate is the command that touches the database.", 0),
            ("Which field type stores a relation to one row of another table?", "ForeignKey", ["CharField", "DecimalField", "FileField"], "ForeignKey holds the primary key of the related row and gives access to the related object.", 1),
            ("When does a QuerySet hit the database?", "When it is evaluated, for example iterated or sliced with a step", ["When it is created", "When the model class is imported", "When migrate runs"], "QuerySets are lazy: creating one only builds the query; iteration, len() and list() evaluate it.", 2),
            ("What does on_delete=models.CASCADE do?", "Deletes the child rows when the parent row is deleted", ["Prevents the parent from being deleted", "Sets the foreign key to NULL", "Copies the child rows"], "CASCADE follows the relation and deletes children; PROTECT and SET_NULL are the alternatives.", 3),
            ("You added a nullable column. Why is no default required?", "Existing rows can receive NULL", ["Django always generates a default", "The column is dropped until the next migrate", "SQLite fills empty strings"], "With null=True the database can store NULL for existing rows, so no value has to be invented.", 1),
            ("What is the admin in Django?", "A generated CRUD interface for registered models", ["A separate database server", "A template engine", "A deployment tool"], "The admin reads model metadata and builds list/detail/edit pages; you register models to expose them.", 2),
            ("Which call returns the related Author object from an Article?", "article.author", ["article.author_id.name", "Article.objects.author", "author.article_set"], "article.author follows the foreign key; author_id only returns the numeric id, and article_set walks the reverse relation.", 3),
            ("Why commit migration files to version control?", "So every environment applies the same schema history", ["Because Django refuses to start without them", "To make the database smaller", "To skip migrate in production"], "Migrations are the schema history; without them another machine cannot reproduce the database.", 0),
        ],
    },
    {
        "title": "Templates and static files",
        "description": "Render HTML safely, reuse layout with template inheritance and serve CSS and images correctly.",
        "reading": [
            "A template is HTML with placeholders. The view passes a context dictionary and the engine substitutes values and runs the template tags.",
            "Inheritance keeps one base.html with the layout; child templates fill blocks. Repeating the header in every page is the smell it removes.",
            "Static files (CSS, JavaScript, images) are not templates: Django collects and serves them through configured paths and the static tag.",
        ],
        "why": "Most Django bugs that look like styling problems are template or static-file paths. Knowing where each file is looked up saves hours of guessing.",
        "use_cases": [
            ("Site layout", "One base template holds the navigation and footer; every page extends it."),
            ("Auto-escaping", "User content is escaped by default, which stops the classic script-injection mistakes."),
        ],
        "sections": [
            (
                "Inheritance in two files",
                "The base defines blocks; the child overrides only what changes.",
                "<!-- base.html -->\n<html><body>{% block content %}{% endblock %}</body></html>\n\n<!-- article.html -->\n{% extends \"base.html\" %}\n{% block content %}<h1>{{ article.title }}</h1>{% endblock %}",
                "Rendered article page inside the shared layout",
            ),
            (
                "Loading a static file",
                "The static tag builds the URL from STATIC_URL, so the same template works in development and production.",
                "{% load static %}\n<link rel=\"stylesheet\" href=\"{% static 'css/site.css' %}\">",
                "<link rel=\"stylesheet\" href=\"/static/css/site.css\">",
            ),
        ],
        "mistakes": [
            (
                "Hardcoding /static/ in templates",
                "The path breaks as soon as STATIC_URL or the storage backend changes.",
                "Use {% static 'file' %} after {% load static %}.",
            ),
            (
                "Turning autoescape off for convenience",
                "Every user-supplied string can inject HTML and scripts into the page.",
                "Keep autoescaping; use |safe only on trusted, sanitised content.",
            ),
        ],
        "challenge": (
            "Which template wins?",
            "A project and an app both contain templates/index.html. Which one does Django load by default and how do you make the app's version unambiguous?",
            "Template loaders are searched in order and the first match wins.",
            "The project-level templates directory (listed first in DIRS) wins; namespace the app file as templates/blog/index.html.",
        ),
        "key_points": [
            "Templates receive a context dictionary from the view.",
            "{% extends %} and {% block %} give layout reuse.",
            "Autoescaping is on by default and protects user content.",
            "{% static %} resolves URLs for CSS, JS and images.",
            "First matching template wins; namespacing avoids collisions.",
        ],
        "questions": [
            ("What does {% extends \"base.html\" %} do?", "Makes the current template inherit blocks from base.html", ["Copies the HTML text into the file", "Includes base.html inside a div", "Redirects to another page"], "extends sets the parent layout and the child overrides its blocks; it is inheritance, not inclusion.", 0),
            ("How is a variable printed in a Django template?", "{{ value }}", ["{% value %}", "${value}", "<value />"], "Double braces interpolate a value; {% %} is for tags such as if and for.", 1),
            ("What does autoescaping do?", "Escapes HTML in values so user text cannot inject markup", ["Compresses the HTML response", "Removes all tags from the template file", "Caches the rendered page"], "Autoescape converts <, >, & and quotes, which neutralises script injection from user content.", 2),
            ("Which tag produces the URL of a static file?", "{% static 'css/site.css' %}", ["{% url 'css/site.css' %}", "{{ static 'css/site.css' }}", "{% include 'css/site.css' %}"], "static resolves against STATIC_URL; url reverses a named route, not a file.", 3),
            ("Two templates share the name index.html. Which one is used?", "The first one found by the configured template loaders", ["The largest file", "The one in the newest app", "Django raises an error"], "Loaders are searched in order and the first match wins, which is why apps namespace their templates.", 1),
            ("What is the context in a template?", "The dictionary of values the view passes to the template", ["The browser's cookies", "The database connection", "The static files folder"], "The view builds a dict and render() exposes it to the template as variables.", 2),
            ("Where do CSS files go in a Django project?", "In a static directory collected by collectstatic", ["In the templates folder", "Next to settings.py", "In the migrations folder"], "Static assets live under static/; collectstatic gathers them for the web server.", 3),
            ("What does the for tag require?", "An iterable and a variable name: {% for item in items %}", ["Only a variable name", "A queryset and a template path", "A URL and a view"], "The for tag iterates any iterable from the context and exposes each element under the chosen name.", 0),
        ],
    },
    {
        "title": "Forms and validation",
        "description": "Accept POST data safely: bind a form, validate it and show field errors without losing input.",
        "reading": [
            "A Django form describes fields and their rules. Bound to data, it validates and produces cleaned values or per-field errors.",
            "ModelForm derives the fields from a model, which keeps the form and the table in sync without duplicating rules.",
            "Every state-changing POST needs a CSRF token, and the view must branch on request.method: GET shows the form, POST validates and saves.",
        ],
        "why": "User input is the largest attack surface of a web app. Forms centralise validation and CSRF handling so each view does not reinvent unsafe parsing.",
        "use_cases": [
            ("Sign-up and login", "Credentials and profile fields go through forms with validation and error messages."),
            ("Admin back office", "ModelForms power the admin's edit pages and can be reused in custom pages."),
        ],
        "sections": [
            (
                "Bind, validate, save",
                "is_valid() runs clean_* methods and field validators; errors stay attached to the bound form.",
                "form = ArticleForm(request.POST)\nif form.is_valid():\n    form.save()\n    return redirect(\"article-list\")",
                "Invalid input -> form.errors[\"title\"] == [\"This field is required.\"]",
            ),
            (
                "A ModelForm",
                "The Meta class picks the model and the fields; labels and widgets come from the model.",
                "class ArticleForm(forms.ModelForm):\n    class Meta:\n        model = Article\n        fields = [\"title\", \"body\"]",
                "HTML form with title and body inputs generated automatically",
            ),
        ],
        "mistakes": [
            (
                "Validating in the template",
                "Client-side checks can be bypassed; the server still receives anything.",
                "Validate in the form or view; the template only displays errors.",
            ),
            (
                "Forgetting {% csrf_token %}",
                "Django rejects the POST with 403 because the middleware cannot verify the token.",
                "Include {% csrf_token %} inside every POST form.",
            ),
        ],
        "challenge": (
            "Where does a custom rule live?",
            "Articles cannot repeat a title. Where do you put that check so both the admin and the public form respect it?",
            "Validation belongs to the form, not the view or template.",
            "In ArticleForm.clean_title(), raising ValidationError; the admin and any view using the form inherit it.",
        ),
        "key_points": [
            "A bound form validates data and exposes errors per field.",
            "ModelForm derives fields from a model.",
            "is_valid() must run before save().",
            "Every POST form needs {% csrf_token %}.",
            "Custom rules go in clean_<field>() or clean().",
        ],
        "questions": [
            ("What does form.is_valid() do?", "Runs the validators and fills cleaned_data or errors", ["Saves the model immediately", "Renders the HTML form", "Checks the CSRF token only"], "is_valid runs field and form validation; saving is a separate, explicit step.", 0),
            ("Which class builds a form from a model?", "ModelForm", ["FormView", "ModelAdmin", "Serializer"], "ModelForm reads the model's fields through the Meta class and keeps form and table aligned.", 1),
            ("Why is {% csrf_token %} required in a POST form?", "So the middleware can verify the request came from your site", ["To encrypt the form data", "To validate the field types", "To remember the user session"], "Without the token the CSRF middleware rejects the POST with 403, which blocks forged cross-site requests.", 2),
            ("Where do you validate that two fields agree?", "In the form's clean() method", ["In the template with an if tag", "In the URLconf", "In the model's __str__"], "clean() runs after the individual fields and can compare them, raising ValidationError on the form.", 3),
            ("What does form.save() return for a ModelForm?", "The saved model instance", ["A boolean", "The cleaned dictionary", "An HttpResponse"], "ModelForm.save() creates or updates the instance and returns it, so the view can redirect to its detail page.", 1),
            ("Which HTTP method should show the empty form?", "GET", ["POST", "PUT", "DELETE"], "GET is safe and idempotent, so the form is rendered without changing data; POST carries the submission.", 2),
            ("What happens to the user's input when validation fails?", "It stays in the bound form so the page can show it again", ["It is discarded and the form is empty", "It is saved in the session", "Django redirects to the home page"], "The bound form keeps the submitted values and errors, which is why render() is called again instead of redirecting.", 3),
            ("Which attribute holds the validated values?", "form.cleaned_data", ["form.data", "form.errors", "form.instance"], "cleaned_data holds the values after validation and type conversion; data is the raw input.", 0),
        ],
    },
    {
        "title": "Auth, permissions and security",
        "description": "Use the built-in user system, protect views and keep the default security middleware in place.",
        "reading": [
            "Django ships an auth app: users, groups, permissions, password hashing and login/logout views. You extend it with a profile or a custom user model instead of writing authentication from scratch.",
            "Views are protected with login_required or LoginRequiredMixin; finer rules use permissions and the user_passes_test decorator.",
            "Security middleware is on by default: CSRF, clickjacking protection, secure cookies and password hashing. Removing it to fix a symptom is how holes appear.",
        ],
        "why": "Authentication and authorisation are easy to get subtly wrong. Django's defaults are conservative; knowing what each one does is what lets you keep them on.",
        "use_cases": [
            ("Members area", "Only logged-in users reach the dashboard; staff-only pages check is_staff."),
            ("Object permissions", "A user may edit only their own articles, checked in the view or a mixin."),
        ],
        "sections": [
            (
                "Protecting a view",
                "The decorator redirects anonymous users to the login page and preserves the next URL.",
                "from django.contrib.auth.decorators import login_required\n\n@login_required\ndef dashboard(request):\n    return render(request, \"dashboard.html\")",
                "Anonymous GET /dashboard/  ->  302 /accounts/login/?next=/dashboard/",
            ),
            (
                "Checking staff",
                "user_passes_test receives a predicate and applies the same redirect behaviour.",
                "from django.contrib.auth.decorators import user_passes_test\n\n@user_passes_test(lambda u: u.is_staff)\ndef reports(request):\n    ...",
                "Non-staff user  ->  redirected to the login page",
            ),
        ],
        "mistakes": [
            (
                "Checking permissions only in the template",
                "The URL is still reachable directly; hiding a link is not authorisation.",
                "Enforce the rule in the view or a mixin, and use the template only to hide what is irrelevant.",
            ),
            (
                "Disabling CSRF because a form failed",
                "The site becomes open to forged POSTs from other origins.",
                "Send the token (form tag or header) instead of removing the middleware.",
            ),
        ],
        "challenge": (
            "Who may edit this article?",
            "A user must only edit articles they wrote. Where do you enforce it, and what does the admin check?",
            "Authorisation is enforced server-side, on every request.",
            "In the view or a mixin: compare request.user with article.author and return 403/404 otherwise; never rely on the template.",
        ),
        "key_points": [
            "The auth app provides users, groups and permissions.",
            "login_required redirects anonymous users.",
            "Permissions are enforced in views, not templates.",
            "Passwords are hashed by the auth system, never stored in plain text.",
            "Keep CSRF and clickjacking middleware enabled.",
        ],
        "questions": [
            ("What does @login_required do?", "Redirects anonymous users to the login page", ["Returns 500 for anonymous users", "Checks a permission name", "Encrypts the response"], "The decorator checks request.user and redirects with a next parameter instead of raising an error.", 0),
            ("Where must an authorisation rule be enforced?", "In the view or a permission check on the server", ["In the template with an if tag", "In the CSS of the page", "In the URL slug"], "Templates only hide UI; the URL remains reachable, so the server must decide.", 1),
            ("How does Django store passwords?", "As a salted hash produced by the configured hasher", ["As plain text in the database", "As a reversible encrypted string", "In the session file"], "Django hashes passwords with a salt; nothing can read the original back.", 2),
            ("Which middleware protects POSTs from other origins?", "CsrfViewMiddleware", ["SecurityMiddleware", "SessionMiddleware", "CommonMiddleware"], "CsrfViewMiddleware validates the token; SecurityMiddleware adds headers such as HSTS.", 3),
            ("Which flag marks a user who may use the admin?", "is_staff", ["is_active", "is_superuser", "is_authenticated"], "is_staff grants admin access; is_superuser grants all permissions on top of that.", 1),
            ("What is a permission in Django?", "A named capability attached to a user or group", ["A decorator that redirects", "A database index", "A template tag"], "Permissions are records such as app.change_article that the auth backend checks for a user or group.", 2),
            ("A user may edit only their own article. What should the view return otherwise?", "403 Forbidden or 404 Not Found", ["A redirect to the home page with no message", "An empty 200 page", "The article read-only"], "Denying explicitly keeps the API honest; hiding the article with 404 also avoids leaking ids.", 3),
            ("Why keep clickjacking protection enabled?", "It stops other sites from framing your pages and capturing clicks", ["It speeds up template rendering", "It compresses POST bodies", "It validates form fields"], "X-Frame-Options denies framing, so a malicious page cannot overlay invisible buttons on yours.", 0),
        ],
    },
]
