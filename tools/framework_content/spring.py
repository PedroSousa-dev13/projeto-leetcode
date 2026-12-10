"""Conteudo do track Spring Boot (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Beans and dependency injection",
        "description": "How the container discovers, creates and wires your objects.",
        "reading": [
            "A Spring application starts by creating an ApplicationContext. Component scanning finds classes annotated with @Component, @Service or @Repository, and the context instantiates each one as a bean.",
            "Dependencies arrive through the constructor, which makes a bean impossible to build in an invalid state and keeps the class testable without a container. @Bean methods in a @Configuration class cover third-party types you cannot annotate.",
        ],
        "why": "Everything else in Spring - transactions, security, web - is a bean. If the wiring is unclear, an annotation that does nothing silently is indistinguishable from one that works, and debugging starts at the wrong layer.",
        "use_cases": [
            ("Service layer", "A service depends on repositories through its constructor and stays a plain class in tests."),
            ("Third-party clients", "A @Bean method builds and configures a library object that Spring then injects."),
        ],
        "sections": [
            (
                "Constructor injection",
                "One constructor means Spring needs no @Autowired annotation.",
                '''@Service
public class ItemService {
    private final ItemRepository repository;

    public ItemService(ItemRepository repository) {
        this.repository = repository;
    }

    public Item find(long id) {
        return repository.findById(id)
            .orElseThrow(() -> new ItemNotFoundException(id));
    }
}''',
                "The context creates ItemRepository first and passes it to the constructor",
            ),
            (
                "A bean for a type you cannot annotate",
                "The method name is the bean name; the return type is what gets injected.",
                '''@Configuration
public class ClockConfig {
    @Bean
    Clock clock() {
        return Clock.systemUTC();
    }
}''',
                "Any bean with a Clock constructor parameter receives the UTC clock",
            ),
        ],
        "mistakes": [
            (
                "Using field injection",
                "The class cannot be created without reflection, the dependency is hidden from the API and a final field is impossible.",
                "Inject through the constructor and keep the field final.",
            ),
            (
                "Assuming a bean is created per request",
                "Singleton is the default, so mutable state in a bean is shared by every request.",
                "Keep beans stateless, or choose the scope deliberately.",
            ),
        ],
        "challenge": (
            "Why does the app fail to start?",
            "Two beans implement PaymentGateway and a service asks for a PaymentGateway parameter. What does the context report, and what are the options?",
            "There is more than one candidate for one injection point.",
            "NoUniqueBeanDefinitionException; fix it with @Primary on one bean, @Qualifier at the injection point, or a condition that keeps only one.",
        ),
        "key_points": [
            "Component scanning turns annotated classes into beans.",
            "Constructor injection is the default and the recommendation.",
            "Beans are singletons unless a scope says otherwise.",
            "@Bean covers types you cannot annotate.",
            "Two candidates need @Primary or @Qualifier.",
        ],
        "questions": [
            ("What does component scanning look for?", "Classes annotated with @Component and its specialisations", ["Every class in the package", "Only @Bean methods", "Classes implementing Serializable"], "The scanner registers annotated types, which is why @Service and @Repository are discovered without extra config.", 0),
            ("Why is constructor injection preferred?", "The dependency is explicit and the object cannot exist half-built", ["It is faster at startup", "It allows null dependencies", "It removes the need for a container"], "A final field set in the constructor guarantees a valid instance and works the same in a plain unit test.", 1),
            ("What is the default bean scope?", "Singleton", ["Prototype", "Request", "Session"], "One instance per context is created and shared, which is safe only for stateless beans.", 2),
            ("When do you need @Qualifier?", "When several beans match one injection point", ["When a bean is lazy", "When the bean is a prototype", "When the class has no interface"], "The qualifier names which candidate to use, and @Primary is the alternative when one is the obvious default.", 3),
            ("What does a @Bean method return type mean for injection?", "The bean can be injected by that type", ["The method is called per request", "The class is not a component", "The type must be final"], "The context registers the returned instance under the method name and the declared type.", 1),
            ("What breaks when a singleton holds request state?", "Concurrent requests overwrite each other's data", ["The context creates two instances", "Transactions stop working", "The bean becomes lazy"], "One instance is shared, so per-request data belongs in a local variable or a request-scoped bean.", 2),
            ("Why prefer interfaces in constructor parameters?", "The service depends on a contract that tests can fake", ["Spring cannot inject classes", "It speeds up proxying", "It removes the need for annotations"], "A test can pass a stub implementing the interface, so the container is not needed to exercise the logic.", 3),
            ("Which lifecycle callback runs after all dependencies are injected?", "A method annotated with @PostConstruct", ["The constructor", "The main method", "The first HTTP request"], "It is the supported place for initialisation that needs the injected collaborators.", 0),
        ],
    },
    {
        "title": "REST controllers and JPA",
        "description": "Expose JSON endpoints and persist entities without writing SQL by hand.",
        "reading": [
            "A @RestController returns objects that are serialised by Jackson. @GetMapping, @PostMapping and friends map HTTP methods, while ResponseEntity or @ResponseStatus sets the status.",
            "Spring Data JPA turns repository interfaces into implementations. Entities are managed inside a transaction, changes are flushed at commit, and lazy associations load on first access.",
        ],
        "why": "Persistence is where a controller stops being a thin adapter: a lazy relation serialised outside a transaction fails, and an unplanned query per row turns a list endpoint into a database storm.",
        "use_cases": [
            ("CRUD API", "A repository, a service and a controller cover the usual endpoints."),
            ("Read models", "A projection query feeds a dashboard without loading whole entities."),
        ],
        "sections": [
            (
                "A controller that sets the status",
                "The location header is built from the created id.",
                '''@RestController
@RequestMapping("/items")
public class ItemController {
    private final ItemService service;

    public ItemController(ItemService service) { this.service = service; }

    @PostMapping
    public ResponseEntity<Item> create(@RequestBody Item item) {
        Item saved = service.create(item);
        return ResponseEntity.created(URI.create("/items/" + saved.getId())).body(saved);
    }
}''',
                "POST /items -> 201 Created, Location: /items/8",
            ),
            (
                "A repository with a derived query",
                "The method name is the query; Spring Data builds the implementation.",
                '''public interface ItemRepository extends JpaRepository<Item, Long> {
    List<Item> findByPriceGreaterThanOrderByName(double price);
}''',
                "select * from item where price > ? order by name",
            ),
        ],
        "mistakes": [
            (
                "Serialising entities with lazy relations",
                "Jackson touches the association outside the transaction and throws LazyInitializationException, or loads half the database.",
                "Return DTOs built inside the transaction, or use a fetch join or projection.",
            ),
            (
                "Building a new entity from the request body",
                "The client can set the id and overwrite another row.",
                "Map only the allowed fields and load the existing entity by id.",
            ),
        ],
        "challenge": (
            "Why does the list endpoint issue 101 queries?",
            "One request returns 100 items and each has a lazy category, and the SQL log shows 101 selects. What is the fix?",
            "One query for the list plus one per item.",
            "Fetch the association with a join fetch (or an entity graph), or project straight into a DTO, so it is one query.",
        ),
        "key_points": [
            "@RestController serialises the returned object.",
            "ResponseEntity sets status, headers and body.",
            "JpaRepository gives CRUD and derived queries.",
            "Changes are flushed at commit inside the transaction.",
            "Lazy associations need a fetch plan before serialising.",
        ],
        "questions": [
            ("What does @RestController add over @Controller?", "The return value is written as the response body", ["It enables transactions", "It scans repositories", "It adds a security filter"], "It combines @Controller and @ResponseBody, so a returned object is serialised instead of resolved as a view name.", 0),
            ("How do you return 201 with a Location header?", "ResponseEntity.created(uri).body(entity)", ["Return the entity with @ResponseStatus(CREATED)", "Return a String with the URL", "Throw a CreatedException"], "ResponseEntity gives control over the status and the headers in one return value.", 1),
            ("When does JPA flush the pending changes?", "At transaction commit, or earlier on a query against the same table", ["On every setter call", "Only when the entity is deleted", "At application shutdown"], "The persistence context batches changes and flushes before commit or when a query needs the new state.", 2),
            ("Why does a lazy association fail during serialisation?", "The transaction and the persistence context are already closed", ["Jackson cannot read collections", "The entity is detached by the database", "The relation is always null"], "Accessing an uninitialised proxy outside an open context raises LazyInitializationException.", 3),
            ("What does a derived query name like findByPriceGreaterThan do?", "Spring Data generates the query from the method name", ["It runs a native SQL string", "It caches the result", "It calls a stored procedure"], "The parser maps the name to a criteria query, which is why renaming a method changes the SQL.", 1),
            ("Why build a DTO instead of returning the entity?", "It controls the exposed fields and the shape of the query", ["Entities cannot be serialised by Jackson", "DTOs are required by JPA", "It avoids the transaction"], "A DTO keeps internal columns and lazy relations out of the JSON and can be filled by a projection.", 2),
            ("Which annotation marks a class as a JPA entity?", "@Entity", ["@Table only", "@Component", "@Repository"], "@Entity registers the class with the persistence unit; @Table customises the table name.", 3),
            ("What is the risk of trusting the id in the request body?", "A client can update a different record than intended", ["The id is ignored by JPA", "The transaction rolls back", "Jackson rejects the field"], "Mass assignment lets a caller choose the identifier; load the row by the path id and map the allowed fields.", 0),
        ],
    },
    {
        "title": "Configuration and profiles",
        "description": "Externalise settings with properties, typed configuration and per-environment profiles.",
        "reading": [
            "application.properties or application.yml holds defaults, and application-{profile}.properties overrides them. Profiles are activated by spring.profiles.active or an environment variable.",
            "@ConfigurationProperties binds a prefix to a class with relaxed binding, so mail.host maps to a host field. Validation annotations on that class stop the app when a value is missing.",
        ],
        "why": "A value that differs between test and production is not code, and a missing one should not appear as a null three layers down. Profiles plus typed properties make the difference visible at startup.",
        "use_cases": [
            ("Local versus cloud", "A dev profile points at localhost, prod reads the URL from the environment."),
            ("Feature toggles", "A property switches an integration on without a new build."),
        ],
        "sections": [
            (
                "Typed configuration with validation",
                "A missing host fails the context with a clear message.",
                '''@ConfigurationProperties(prefix = "mail")
@Validated
public record MailProperties(
    @NotBlank String host,
    @DefaultValue("587") int port) {}''',
                "mail.host missing -> the application refuses to start, naming the property",
            ),
            (
                "A profile-specific override",
                "The base file holds the default and the profile file changes it.",
                '''# application.yml
mail:
  host: smtp.prod.example
  port: 587

# application-dev.yml
mail:
  host: localhost
  port: 1025''',
                "spring.profiles.active=dev -> host localhost, port 1025",
            ),
        ],
        "mistakes": [
            (
                "Reading values with @Value everywhere",
                "Keys are strings scattered through the code, so a rename compiles and fails at runtime.",
                "Bind a prefix to a typed @ConfigurationProperties class and inject that.",
            ),
            (
                "Committing production credentials",
                "The repository becomes the leak and rotation means rewriting history.",
                "Keep secrets out of the files and read them from the environment or a secret manager.",
            ),
        ],
        "challenge": (
            "Which value is used?",
            "application.yml sets mail.port to 587, application-prod.yml sets 25, and MAIL_PORT=2525 is exported while the prod profile is active. Which port does the app use?",
            "Spring Boot has a documented order of property sources.",
            "2525 - environment variables outrank profile files, which outrank the default file.",
        ),
        "key_points": [
            "Properties files hold defaults; profile files override them.",
            "Relaxed binding maps kebab-case keys to fields.",
            "@ConfigurationProperties is the typed way to read a prefix.",
            "Validation on the properties class fails the startup.",
            "Environment variables outrank the files.",
        ],
        "questions": [
            ("What activates application-prod.yml?", "The prod profile being active", ["The file name alone", "A @Profile on the main class", "The production build"], "Profile-specific files load only when the profile is active, through spring.profiles.active or an environment variable.", 0),
            ("What is relaxed binding?", "Keys in kebab-case, camelCase or underscores map to the same field", ["Any key is accepted without a prefix", "Properties are read lazily", "Defaults are generated"], "The binder normalises the names, so mail.smtp-host and mail.smtpHost fill the same property.", 1),
            ("Why add @Validated to a @ConfigurationProperties class?", "Invalid or missing values fail the startup", ["It enables caching", "It activates a profile", "It reloads the file"], "The constraints are checked when the properties are bound, so misconfiguration is caught before serving traffic.", 2),
            ("Which source wins over application.yml?", "An environment variable with the matching key", ["A value in a @Value field", "The default in the code", "A comment in the file"], "Environment variables are added later in the property source order, so they override the packaged files.", 3),
            ("What does @ConfigurationProperties(prefix = \"mail\") bind?", "Every mail.* key to the class fields", ["Only mail.host", "The whole environment", "The class to a database table"], "The prefix selects the subtree and the fields map by name, which removes the per-key @Value lookups.", 1),
            ("Where should a database password come from in production?", "The environment or a secret manager", ["application.yml committed", "A constant in the repository", "The test resources folder"], "Packaged files are readable by anyone with the artifact, so secrets come from the runtime environment.", 2),
            ("What happens when a required property is absent and validation is on?", "The application fails to start", ["The field is null at runtime", "The property is skipped", "A warning is logged"], "Failing fast is the point: the deploy stops instead of failing on a request that needs the value.", 3),
            ("Why keep a dev profile instead of editing the main file?", "The same artifact runs everywhere with a different profile", ["Profiles are faster to load", "The main file cannot hold defaults", "Profiles disable validation"], "Configuration stays outside the build, which is what makes one artifact deployable to every environment.", 0),
        ],
    },
    {
        "title": "Validation and error handling",
        "description": "Reject bad input at the edge and answer failures with one consistent JSON shape.",
        "reading": [
            "jakarta.validation annotations on a request body, combined with @Valid, make Spring validate before the method runs. A failure becomes MethodArgumentNotValidException with the field errors.",
            "@RestControllerAdvice collects @ExceptionHandler methods for the whole application, so every error leaves as the same problem-details body rather than a stack trace or an HTML page.",
        ],
        "why": "An API is judged by its failures. Consistent error bodies let clients show a field message, and a handler that hides internal details prevents leaks while keeping the trace in the log.",
        "use_cases": [
            ("Form APIs", "Each field error maps back to the input that caused it."),
            ("Domain errors", "A not-found or conflict exception becomes 404 or 409 with a message."),
        ],
        "sections": [
            (
                "Validating the body",
                "@Valid triggers the annotations; the handler only sees valid data.",
                '''public record CreateItem(
    @NotBlank String name,
    @Positive double price) {}

@PostMapping
public ResponseEntity<Item> create(@Valid @RequestBody CreateItem body) { ... }''',
                "POST {\"name\":\"\",\"price\":-1} -> 400 with errors for name and price",
            ),
            (
                "One handler for the whole app",
                "The advice intercepts the exception and builds the response.",
                '''@RestControllerAdvice
public class ApiErrors {
    @ExceptionHandler(ItemNotFoundException.class)
    public ProblemDetail notFound(ItemNotFoundException e) {
        ProblemDetail p = ProblemDetail.forStatus(404);
        p.setDetail(e.getMessage());
        return p;
    }
}''',
                "GET /items/99 -> 404 {\"status\":404,\"detail\":\"Item 99 not found\"}",
            ),
        ],
        "mistakes": [
            (
                "Catching Exception in every controller",
                "The same code is copied everywhere and one forgotten route leaks a stack trace.",
                "Centralise the mapping in an @RestControllerAdvice.",
            ),
            (
                "Returning 200 with an error field",
                "Clients, proxies and monitoring all read it as success.",
                "Use the status that matches the outcome and keep the message in the body.",
            ),
        ],
        "challenge": (
            "Which code for a duplicate email?",
            "The payload is valid but the email already exists. 400, 409 or 422?",
            "The request is fine; the state is not.",
            "409 Conflict, raised by the service and mapped in the advice.",
        ),
        "key_points": [
            "@Valid runs the bean validation before the method.",
            "Field errors arrive as MethodArgumentNotValidException.",
            "@RestControllerAdvice centralises the error mapping.",
            "ProblemDetail gives a standard error body.",
            "Never expose stack traces to clients.",
        ],
        "questions": [
            ("What does @Valid on a request body do?", "Runs the validation annotations before the method executes", ["Converts the body to JSON", "Checks the database", "Adds a security filter"], "The validator inspects the object and throws when a constraint fails, so the handler receives valid data only.", 0),
            ("Which exception carries the field errors of an invalid body?", "MethodArgumentNotValidException", ["IllegalArgumentException", "DataIntegrityViolationException", "HttpMessageNotReadableException"], "It wraps the binding result, and the default handler maps it to a 400 with the field messages.", 1),
            ("What does @RestControllerAdvice apply to?", "Exception handlers and bindings across all controllers", ["Only the annotated controller", "The repositories", "The test context"], "The advice is registered globally, which is why one class can define the error contract of the API.", 2),
            ("Which status fits a duplicate unique key?", "409 Conflict", ["400 Bad Request", "404 Not Found", "500 Internal Server Error"], "The request is well formed but conflicts with existing state, which is what 409 expresses.", 3),
            ("What should the client see for an unexpected exception?", "A generic 500 body, with the trace only in the log", ["The stack trace", "The SQL statement", "An empty 200"], "Internal details help attackers and confuse clients; the log keeps the diagnosis.", 1),
            ("Why validate in the service as well as the controller?", "Some callers do not go through the web layer", ["The controller validation is optional", "Bean validation is unreliable", "It makes the API faster"], "A scheduled job or another service calls the same method, so the rule belongs where the invariant is enforced.", 2),
            ("What does ProblemDetail give you?", "A standard error shape with status, title and detail", ["A stack trace serialiser", "A retry policy", "A validation group"], "It follows RFC 7807, so clients can parse errors from any endpoint in the same way.", 3),
            ("Which annotation maps an exception to a response?", "@ExceptionHandler", ["@ResponseStatus only", "@ControllerAdvice only", "@Valid"], "@ExceptionHandler names the exception, and returning a body plus a status produces the response.", 0),
        ],
    },
    {
        "title": "Testing with MockMvc and Boot Test",
        "description": "Slice tests for the web layer and full context tests for the wiring.",
        "reading": [
            "@WebMvcTest loads only the web slice: controllers, filters and the advice, with the services mocked. MockMvc sends a request through the dispatcher without a server.",
            "@SpringBootTest starts the whole context for integration tests, and @MockitoBean replaces a bean that must not run for real. Testcontainers gives a real database when the query matters.",
        ],
        "why": "Two kinds of tests catch different bugs: the slice test proves the HTTP contract quickly, and the full test proves the wiring. Using only one of them leaves half the system unverified.",
        "use_cases": [
            ("Contract tests", "A slice test asserts the 400 body for an invalid field."),
            ("Repository tests", "A container-backed test proves the derived query and the mapping."),
        ],
        "sections": [
            (
                "A web slice test",
                "The service is a mock; the controller and the serialisation are real.",
                '''@WebMvcTest(ItemController.class)
class ItemControllerTest {
    @Autowired MockMvc mvc;
    @MockitoBean ItemService service;

    @Test
    void missing_item_is_404() throws Exception {
        when(service.find(99)).thenThrow(new ItemNotFoundException(99));
        mvc.perform(get("/items/99"))
           .andExpect(status().isNotFound());
    }
}''',
                "One test, no server, no database",
            ),
            (
                "A full context test",
                "The real beans are wired and the HTTP layer is exercised.",
                '''@SpringBootTest(webEnvironment = RANDOM_PORT)
class ItemApiTest {
    @Autowired TestRestTemplate rest;

    @Test
    void creates_an_item() {
        var res = rest.postForEntity("/items", new CreateItem("x", 2.5), Item.class);
        assertThat(res.getStatusCode()).isEqualTo(HttpStatus.CREATED);
        assertThat(res.getHeaders().getLocation()).isNotNull();
    }
}''',
                "The app starts on a random port and the request is real",
            ),
        ],
        "mistakes": [
            (
                "Using @SpringBootTest for every test",
                "The context start dominates the suite and the feedback loop becomes too slow to use.",
                "Use a slice test for the web or data layer and reserve the full context for the wiring.",
            ),
            (
                "Mocking the repository in an integration test",
                "The test proves nothing about the query or the mapping, which is the part most likely to be wrong.",
                "Use a real database, ideally a container, for repository tests.",
            ),
        ],
        "challenge": (
            "Why does the slice test fail to start?",
            "@WebMvcTest fails because ItemService is missing, although it exists in the app. What is expected here?",
            "The slice does not scan services.",
            "Declare the collaborator as a mock, such as @MockitoBean ItemService, so the controller has something to inject.",
        ),
        "key_points": [
            "@WebMvcTest loads only the web layer.",
            "MockMvc exercises the dispatcher without a server.",
            "@MockitoBean replaces a bean in the context.",
            "@SpringBootTest covers the wiring end to end.",
            "Repository tests need a real database.",
        ],
        "questions": [
            ("What does @WebMvcTest load?", "The web layer, with the rest of the beans mocked", ["The whole application", "Only the repositories", "Only the configuration properties"], "The slice keeps the test fast by loading controllers, filters and advice without the services or the database.", 0),
            ("What does MockMvc do?", "Sends a request through the dispatcher and asserts the response", ["Starts a server on a port", "Calls the controller method directly", "Replaces the database"], "It exercises routing, binding, validation and serialisation without the network.", 1),
            ("How do you supply a fake service to a slice test?", "Declare it as @MockitoBean", ["Add @Component to the test", "Use @Autowired with a null", "Start the full context"], "The annotation registers a mock in the test context, so the controller receives it instead of the real service.", 2),
            ("When is @SpringBootTest the right choice?", "When the wiring between layers is what you need to verify", ["For every controller method", "When there is no service layer", "To test a private method"], "It starts the context, which is exactly what proves the beans and configuration work together.", 3),
            ("Why test a repository with a real database?", "The query translation and mapping are the code under test", ["Mocks are not allowed in tests", "The container is faster", "Spring Data needs a schema at build time"], "A mock repository verifies nothing about the derived query, so a container gives real SQL and real mapping.", 1),
            ("What does status().isBadRequest() assert in MockMvc?", "The response status code is 400", ["The body contains a message", "The request was rejected by security", "The controller was not called"], "The matcher checks the status; body assertions are added with jsonPath or content().", 2),
            ("What is the cost of using the full context everywhere?", "Slow startup per test class and a suite that discourages running it", ["Flaky results", "Missing coverage", "No access to the beans"], "Context startup dominates, so a suite of full tests becomes too slow for the inner loop.", 3),
            ("Which test proves a 201 carries a Location header?", "A full request asserting the status and the header", ["A unit test of the service", "A test of the entity", "A check of the controller source"], "Only the HTTP layer produces the header, so the assertion has to happen there.", 0),
        ],
    },
]
