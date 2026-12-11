"""Conteudo do track Symfony (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Routing and controllers",
        "description": "Map a URL to a controller action and read the request data that arrives.",
        "reading": [
            "Symfony routing connects an HTTP request to a controller. Routes can be declared with attributes on controller methods, in YAML or XML, and the router matches the path, method and host before dispatching.",
            "Controllers are services: they are instantiated by the container and can receive dependencies through the constructor. The Request object carries parameters, files and headers, and route parameters become method arguments automatically.",
        ],
        "why": "A predictable routing layer keeps URLs stable and controllers focused on handling a request instead of parsing it.",
        "use_cases": [
            ("Attribute routes", "A controller method carries its route directly above it, keeping the mapping visible."),
            ("Param converters", "A path segment becomes a Doctrine entity before the action runs."),
        ],
        "sections": [
            (
                "A controller with an attribute route",
                "The attribute declares the path and method; the parameter is converted automatically.",
                "#[Route('/posts/{id}', name: 'post_show', methods: ['GET'])]\npublic function show(Post $post): Response\n{\n    return $this->render('posts/show.html.twig', ['post' => $post]);\n}",
                "GET /posts/7 -> renders posts/show.html.twig with $post loaded",
            ),
            (
                "Reading request input",
                "The Request object exposes query, request and files.",
                "public function search(Request $request): Response\n{\n    $q = $request->query->get('q', '');\n    $page = $request->query->getInt('page', 1);\n    return $this->render('search.html.twig', ['q' => $q, 'page' => $page]);\n}",
                "query->get returns the value or the default; getInt casts to int",
            ),
        ],
        "mistakes": [
            (
                "Putting business logic in the controller",
                "The controller grows until it is untestable and shared logic is duplicated.",
                "Move logic into a service and keep the controller as a thin adapter.",
            ),
            (
                "Hard-coding paths instead of using route names",
                "Templates and redirects break when a URI changes.",
                "Name every route and generate URLs with path('post_show', ['id' => $post->getId()]).",
            ),
        ],
        "challenge": (
            "404 or 405?",
            "A route exists for /posts only as POST. What does GET /posts return, and why?",
            "The path matches; the method does not.",
            "405 Method Not Allowed, because the router matched the path and rejected the method.",
        ),
        "key_points": [
            "Routes connect a request to a controller action.",
            "Attributes keep the mapping next to the code.",
            "Param converters turn path segments into objects.",
            "Named routes keep URLs out of templates.",
            "The Request object is the single entry point for input.",
        ],
        "questions": [
            ("What does a Route attribute declare?", "The path, method and name of a route", ["A database query", "A template", "A service"], "The attribute registers the mapping directly on the controller method.", 0),
            ("How do you read a query parameter with a default of 1?", "$request->query->get('page', 1)", ["$request->get('page')", "$request->input('page', 1)", "$_GET['page'] ?? 1"], "The query bag exposes get with a default and typed helpers such as getInt.", 1),
            ("What does a param converter do?", "Turns a path segment into an object before the action runs", ["Validates the CSRF token", "Renders a template", "Opens a transaction"], "Converters such as DoctrineParamConverter load the entity from the database.", 2),
            ("Why name a route instead of hard-coding its path?", "The URL follows the rule if it changes", ["It is shorter to type", "It adds caching", "It enables HTTPS"], "path() resolves the name through the route map.", 3),
            ("What does methods: ['GET'] restrict?", "The rule answers GET requests only", ["The route returns JSON only", "The route is read-only in the database", "The route skips authentication"], "Other verbs receive a 405 response from the router.", 1),
            ("Which object gives access to the incoming request?", "The Request injected into the action", ["A global array shared by all requests", "The container", "The response object"], "The request is bound to the current request lifecycle.", 2),
            ("What does throwing NotFoundHttpException do?", "Stops execution and returns a 404 response", ["Returns null", "Redirects home", "Logs and continues"], "The exception is converted to the matching HTTP error by the kernel.", 3),
            ("Why does a POST-only route return 405 to GET?", "The path exists but not for that method", ["The route has a typo", "The client sent no body", "The router caches the error"], "The router distinguishes an unknown path from a known path with a wrong method.", 0),
        ],
    },
    {
        "title": "Doctrine ORM",
        "description": "Map database rows to objects and query them with the entity manager.",
        "reading": [
            "Doctrine is a data mapper: entities are plain PHP objects and persistence is handled by the EntityManager. Unlike active record, entities do not know how they are stored.",
            "Queries go through the QueryBuilder or DQL. Repositories encapsulate common queries, and associations are loaded lazily or with fetch joins to avoid extra queries.",
        ],
        "why": "Separating the domain model from persistence keeps entities testable and makes the database an implementation detail rather than the centre of the code.",
        "use_cases": [
            ("Listing with filters", "A repository builds a QueryBuilder from request parameters and paginates the result."),
            ("Nested data", "A fetch join loads an association in the same query."),
        ],
        "sections": [
            (
                "An entity and a repository",
                "The entity is a plain object; the repository queries it.",
                "#[ORM\\Entity]\n#[ORM\\Table(name: 'posts')]\nclass Post\n{\n    #[ORM\\Id, ORM\\GeneratedValue]\n    private ?int $id = null;\n\n    #[ORM\\Column]\n    private string $title;\n\n    #[ORM\\OneToMany(targetEntity: Comment::class, mappedBy: 'post')]\n    private Collection $comments;\n}",
                "Maps the Post class to the posts table",
            ),
            (
                "Querying with the QueryBuilder",
                "Constraints chain into DQL that becomes SQL.",
                "$qb = $this->createQueryBuilder('p')\n    ->where('p.published = :pub')\n    ->setParameter('pub', true)\n    ->orderBy('p.createdAt', 'DESC')\n    ->setMaxResults(15);\n\n$posts = $qb->getQuery()->getResult();",
                "SELECT p FROM Post p WHERE p.published = :pub ORDER BY p.createdAt DESC",
            ),
        ],
        "mistakes": [
            (
                "N+1 queries in a loop",
                "Accessing a lazy association inside a foreach triggers one query per row.",
                "Use a fetch join or fetch=" + '"EAGER"' + " on the association.",
            ),
            (
                "Putting query logic in controllers",
                "Queries get duplicated and are hard to test in isolation.",
                "Move them into repository methods named after the use case.",
            ),
        ],
        "challenge": (
            "Why does a fetch join help?",
            "A listing shows 50 posts and their author. Compare the query count with and without the join.",
            "Count the queries, not the rows.",
            "Without the join: 1 + 50 queries. With a fetch join: 1 query.",
        ),
        "key_points": [
            "Entities are plain PHP objects.",
            "The EntityManager persists and loads them.",
            "Repositories encapsulate queries.",
            "Fetch joins avoid N+1 queries.",
            "DQL is object-oriented SQL.",
        ],
        "questions": [
            ("What is Doctrine's mapping style?", "Data mapper: entities are plain objects", ["Active record", "Raw SQL only", "Key-value store"], "Entities do not know how they are persisted; the EntityManager handles that.", 0),
            ("How do you avoid N+1 queries?", "Use a fetch join or eager fetching", ["Disable lazy loading", "Add an index", "Cache the entity"], "A fetch join loads the association in the same query.", 1),
            ("What does the QueryBuilder produce?", "DQL that is converted to SQL", ["Raw PHP", "A migration", "A template"], "The builder composes DQL, which the ORM translates to SQL for the driver.", 2),
            ("Where do reusable queries belong?", "In repository methods", ["In controllers", "In templates", "In middleware"], "Repositories keep query logic named and testable.", 3),
            ("What is the EntityManager's role?", "Persisting and loading entities", ["Rendering views", "Routing requests", "Caching config"], "It is the central service for database interaction.", 1),
            ("How do you persist a new entity?", "$entityManager->persist($entity); $entityManager->flush();", ["$entity->save()", "DB::insert(...)", "$entityManager->create($entity)"], "persist schedules the insert; flush executes it.", 2),
            ("What does a migration tool such as Doctrine Migrations do?", "Versions schema changes in code", ["Compiles templates", "Runs tests", "Caches queries"], "Migrations make schema changes repeatable across environments.", 3),
            ("Why keep entities free of persistence code?", "So they stay testable and reusable", ["Because PHP is slow", "Because Doctrine forbids it", "Because templates need it"], "A plain object can be tested without a database.", 0),
        ],
    },
    {
        "title": "Twig templates",
        "description": "Render HTML with inheritance, filters and safe output.",
        "reading": [
            "Twig is Symfony's templating engine. It compiles to PHP and caches the result. Templates use {{ }} for output, which is auto-escaped, and {% %} for control flow.",
            "Layouts are shared through extends and block, while includes and macros keep reusable pieces small. Filters and functions format values without extra PHP code.",
        ],
        "why": "Templates are where data meets markup. Twig's autoescaping and inheritance keep layouts in one place and prevent the duplication and XSS that plague hand-written PHP.",
        "use_cases": [
            ("Shared layout", "A base template holds the navigation and each page fills the content block."),
            ("Formatting values", "Filters turn dates, money and lists into readable text."),
        ],
        "sections": [
            (
                "Inheritance in two files",
                "The child declares which blocks it fills; the rest comes from the parent.",
                "{# templates/base.html.twig #}\n<html><body>\n    {% block content %}{% endblock %}\n</body></html>\n\n{# templates/posts/show.html.twig #}\n{% extends 'base.html.twig' %}\n{% block content %}\n    <h1>{{ post.title }}</h1>\n{% endblock %}",
                "Renders the base layout with the post title inside content",
            ),
            (
                "Escaping and filters",
                "A variable is escaped; the raw filter opts out and needs trusted input.",
                "{{ user_comment }}          {# escaped #}\n{{ user_comment|raw }}     {# raw HTML, dangerous #}\n{{ total|number_format(2) }}  {# 12.35 #}",
                "&lt;b&gt;hi&lt;/b&gt; vs <b>hi</b>",
            ),
        ],
        "mistakes": [
            (
                "Disabling autoescaping for convenience",
                "Any user-controlled value becomes script, which is stored XSS.",
                "Keep autoescaping on and reserve |raw for HTML you generated yourself.",
            ),
            (
                "Querying the database inside a template",
                "Templates get hard to test and hide slow queries in the view layer.",
                "Prepare the data in the controller and pass a plain structure to the template.",
            ),
        ],
        "challenge": (
            "Which value is escaped?",
            "A controller passes comment='<b>hi</b>' and the template uses {{ comment }}. What HTML reaches the browser?",
            "Autoescaping is on by default for {{ }}.",
            "&lt;b&gt;hi&lt;/b&gt; - the tags show as text, not interpreted.",
        ),
        "key_points": [
            "Twig compiles to PHP and caches the result.",
            "extends and block share a layout between pages.",
            "{{ }} escapes output; |raw does not.",
            "Filters format values without extra PHP code.",
            "Macros and includes keep reusable pieces small.",
        ],
        "questions": [
            ("Where does Twig search for templates by default?", "The templates folder", ["The public folder", "The var folder", "The src folder"], "Templates live under templates/, and names use the folder path.", 0),
            ("What does {% extends 'base.html.twig' %} do?", "Makes the current template fill the blocks of the parent", ["Copies the parent into the page", "Imports a macro", "Includes a partial at that point"], "extends sets up inheritance: the parent renders and the child supplies the blocks it overrides.", 1),
            ("What happens to a variable containing <b>hi</b> in {{ }}?", "It is printed as escaped text", ["It becomes bold", "It is removed", "It raises a template error"], "Twig escapes the value, so the tags render as visible text.", 2),
            ("When is the raw filter acceptable?", "Only on HTML you generated or sanitised yourself", ["On any user comment", "On every variable to speed up rendering", "Never, because it does not exist"], "raw marks a value as trusted markup; using it on user input creates XSS.", 3),
            ("How does a Twig template iterate a list?", "{% for item in items %} ... {% endfor %}", ["{{ for item in items }}", "{% loop items %}", "{% each items as item %}"], "Control flow uses statement blocks with percent signs, while double braces only output values.", 1),
            ("Why keep queries out of templates?", "Templates should only format data the controller prepared", ["Twig cannot call PHP functions", "Queries are slower in HTML", "Symfony forbids it at startup"], "A template that fetches data is untestable and hides latency.", 2),
            ("What does the public folder usually hold?", "CSS, JavaScript and images served to the browser", ["Templates", "Migrations", "PHP modules"], "Assets under public/ are served directly by the web server.", 3),
            ("Which tag includes another template?", "{% include 'partial.html.twig' %}", ["{% extends ... %}", "{% import ... %}", "{{ include(...) }}"], "include renders a partial in place, sharing the current context.", 0),
        ],
    },
    {
        "title": "Services and dependency injection",
        "description": "Wire classes together through the container instead of new.",
        "reading": [
            "Symfony's service container builds and injects objects. Services are declared in configuration or discovered by autowiring, and a controller receives them through constructor arguments.",
            "Autowiring resolves dependencies by type-hint, while autoconfiguration applies tags and interfaces automatically. This keeps wiring declarative and makes swapping implementations easy.",
        ],
        "why": "Dependency injection makes code testable and decoupled: a class declares what it needs, and the container supplies it, so tests can pass fakes without touching production wiring.",
        "use_cases": [
            ("Service classes", "A mailer service is injected into controllers and commands alike."),
            ("Interface binding", "Bind an interface to an implementation in one place and swap it per environment."),
        ],
        "sections": [
            (
                "A service and its injection",
                "The controller declares the dependency; the container supplies it.",
                "class Mailer\n{\n    public function send(string $to, string $subject): void { ... }\n}\n\nclass UserController extends AbstractController\n{\n    public function __construct(private Mailer $mailer) {}\n\n    #[Route('/users', methods: ['POST'])]\n    public function create(): Response\n    {\n        $this->mailer->send('a@b.com', 'Welcome');\n        return new Response('ok');\n    }\n}",
                "The Mailer is built once and injected into the controller",
            ),
            (
                "Autowiring and tags",
                "Interfaces are bound to implementations in configuration.",
                "# config/services.yaml\nservices:\n    _defaults:\n        autowire: true\n        autoconfigure: true\n    App\\Service\\MailerInterface:\n        class: App\\Service\\SmtpMailer",
                "Any constructor asking for MailerInterface receives SmtpMailer",
            ),
        ],
        "mistakes": [
            (
                "Using new inside a service",
                "The dependency is hard-coded, so tests cannot replace it and configuration is ignored.",
                "Declare the dependency as a constructor argument and let the container inject it.",
            ),
            (
                "Making services stateful",
                "Shared state leaks between requests and breaks concurrency.",
                "Keep services stateless; pass request-specific data as method arguments.",
            ),
        ],
        "challenge": (
            "Why prefer constructor injection?",
            "A service needs a logger. Compare constructor injection with fetching it from a global container.",
            "Think about testability and lifecycle.",
            "Constructor injection makes the dependency visible and replaceable in tests; a global lookup hides it and couples the code to the container.",
        ),
        "key_points": [
            "The container builds and injects objects.",
            "Autowiring resolves dependencies by type-hint.",
            "Autoconfiguration applies tags and interfaces.",
            "Constructor injection keeps dependencies visible.",
            "Services should be stateless.",
        ],
        "questions": [
            ("What does autowiring do?", "Resolves constructor dependencies by type-hint", ["Compiles templates", "Runs migrations", "Caches config"], "The container reads the type-hints and supplies the matching services.", 0),
            ("Why avoid new inside a service?", "It hard-codes the dependency and blocks testing", ["Because PHP is slow", "Because Symfony forbids it", "Because of caching"], "Hard-coded dependencies cannot be replaced with fakes in tests.", 1),
            ("How does a controller receive a service?", "Through its constructor", ["Through a global variable", "Through $_SESSION", "Through a template"], "Constructor injection makes the dependency explicit and injectable.", 2),
            ("What does autoconfiguration do?", "Applies tags and interfaces automatically", ["Renames services", "Compiles assets", "Runs seeders"], "It reduces boilerplate by detecting interfaces and tagging services.", 3),
            ("Where are service bindings declared?", "In services.yaml or PHP config", ["In the controller", "In a template", "In .env"], "Configuration wires interfaces to implementations.", 1),
            ("Why keep services stateless?", "To avoid leaking state between requests", ["Because of memory limits", "Because of caching", "Because of templates"], "Shared mutable state breaks concurrency and tests.", 2),
            ("What is a service tag used for?", "Marking a service for a specific purpose", ["Renaming it", "Caching it", "Deleting it"], "Tags let the container find all services of a kind, such as event subscribers.", 3),
            ("How do you swap an implementation per environment?", "Bind the interface differently in each config", ["Edit the source", "Use a global variable", "Rename the class"], "Configuration-driven binding keeps code unchanged across environments.", 0),
        ],
    },
    {
        "title": "Console and commands",
        "description": "Run tasks from the terminal with Symfony Console.",
        "reading": [
            "Symfony Console builds command-line tools. A command extends Command, declares its arguments and options in configure(), and runs its logic in execute().",
            "Commands are registered in the container and invoked through bin/console. They can read input, write formatted output and return an exit code, which makes them scriptable.",
        ],
        "why": "Background tasks, imports and maintenance jobs need a CLI entry point. Console commands give them structure, help and exit codes for free.",
        "use_cases": [
            ("Data import", "A command reads a CSV and creates entities in batches."),
            ("Maintenance", "A command clears caches or rebuilds search indexes."),
        ],
        "sections": [
            (
                "A command with arguments",
                "configure declares input; execute runs the logic.",
                "class ImportUsersCommand extends Command\n{\n    protected function configure(): void\n    {\n        $this->setName('app:import-users')\n            ->addArgument('file', InputArgument::REQUIRED);\n    }\n\n    protected function execute(InputInterface $input, OutputInterface $output): int\n    {\n        $file = $input->getArgument('file');\n        // import ...\n        $output->writeln('Done');\n        return Command::SUCCESS;\n    }\n}",
                "bin/console app:import-users users.csv -> Done",
            ),
            (
                "Formatted output",
                "The SymfonyStyle helper prints tables and progress bars.",
                "$io = new SymfonyStyle($input, $output);\n$io->title('Importing');\n$io->progressStart(100);\n// ...\n$io->progressFinish();\n$io->success('Imported 100 users');",
                "Prints a title, a progress bar and a success message",
            ),
        ],
        "mistakes": [
            (
                "Returning 0 on failure",
                "Scripts and CI cannot tell that the command failed.",
                "Return Command::FAILURE (or a non-zero code) on error.",
            ),
            (
                "Doing heavy work in the constructor",
                "The command runs logic even when only help is requested.",
                "Keep configure() declarative and put work in execute().",
            ),
        ],
        "challenge": (
            "Why return an exit code?",
            "A cron job runs bin/console app:reindex nightly. Why must the command return a non-zero code on failure?",
            "Cron and CI rely on exit codes.",
            "A non-zero exit code tells cron and CI that the job failed, so alerts and retries can fire.",
        ),
        "key_points": [
            "Commands extend Command and implement configure and execute.",
            "Arguments and options are declared, not parsed by hand.",
            "execute returns an exit code.",
            "SymfonyStyle formats output.",
            "Commands are registered through the container.",
        ],
        "questions": [
            ("Where is a command's logic placed?", "In the execute() method", ["In the constructor", "In configure()", "In a template"], "configure() only declares input; execute() runs the work.", 0),
            ("What should execute() return on success?", "Command::SUCCESS (0)", ["Command::FAILURE", "null", "true"], "The return code signals success or failure to the shell.", 1),
            ("How do you declare a required argument?", "addArgument('file', InputArgument::REQUIRED)", ["addOption('file')", "$argv[1]", "new Argument('file')"], "Arguments are positional; options use flags.", 2),
            ("Why avoid work in the constructor?", "It runs even when only help is requested", ["Because PHP is slow", "Because of caching", "Because of templates"], "Constructors should stay cheap and side-effect free.", 3),
            ("What does SymfonyStyle provide?", "Formatted output such as tables and progress bars", ["Database access", "Routing", "Templating"], "It wraps the input/output streams with helpers.", 1),
            ("How is a command invoked?", "bin/console app:command-name", ["php command.php", "composer run", "symfony serve"], "The console entry point discovers registered commands.", 2),
            ("What exit code indicates failure?", "A non-zero code such as Command::FAILURE", ["0", "1 only for syntax errors", "null"], "A non-zero exit code tells cron and CI that the command failed.", 3),
            ("Why use commands for imports?", "They are scriptable and return exit codes", ["Because controllers cannot read files", "Because of caching", "Because of routing"], "CLI tasks need structure and reliable exit codes.", 0),
        ],
    },
]
