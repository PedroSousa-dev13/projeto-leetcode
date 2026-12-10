"""Conteudo do track Quarkus (FW-2/FW-3). Ver tools/build-framework-modules.py."""

MODULES = [
    {
        "title": "Boot, config and CDI",
        "description": "Why Quarkus starts fast and how beans and configuration are wired.",
        "reading": [
            "Quarkus moves work to build time: the container, the extension wiring and much of the reflection metadata are prepared when the application is packaged, so startup only assembles what already exists.",
            "Beans are CDI beans with scopes such as @ApplicationScoped and @RequestScoped. Configuration lives in application.properties, is read through @ConfigProperty or a typed @ConfigMapping, and supports the %dev and %prod prefixes.",
        ],
        "why": "Build-time processing is the whole premise of Quarkus, and it explains both the fast startup and the errors that only appear when something cannot be resolved ahead of time. Configuration follows the same rule: mismatches surface at build or boot.",
        "use_cases": [
            ("Container workloads", "A small memory footprint and a startup measured in tens of milliseconds."),
            ("Per-environment settings", "The same jar runs in dev and prod with different profile values."),
        ],
        "sections": [
            (
                "A scoped bean with configuration",
                "The value is injected at startup; the bean lives for the application.",
                '''@ApplicationScoped
public class GreetingService {
    @ConfigProperty(name = "greeting.prefix", defaultValue = "Hello")
    String prefix;

    public String greet(String name) {
        return prefix + ", " + name;
    }
}''',
                "greeting.prefix=Ola -> greet(\"Ana\") returns \"Ola, Ana\"",
            ),
            (
                "Profile-specific configuration",
                "The prefix selects the profile; the value without a prefix is the default.",
                '''# application.properties
greeting.prefix=Hello
%dev.greeting.prefix=Ola
%test.greeting.prefix=Hi''',
                "./mvnw quarkus:dev -> Ola\n@QuarkusTest -> Hi\njar in prod -> Hello",
            ),
        ],
        "mistakes": [
            (
                "Assuming runtime reflection works like a traditional stack",
                "A library that relies on reflection needs an extension or registration, otherwise the native build fails.",
                "Use an extension when one exists, and register reflection explicitly when it does not.",
            ),
            (
                "Injecting a bean into a class you created with new",
                "CDI only injects into beans it controls, so the new object has null dependencies.",
                "Make the class a bean and let the container create it, or pass the dependency in.",
            ),
        ],
        "challenge": (
            "Why does the dev profile value leak into tests?",
            "application.properties sets %dev.greeting.prefix=Ola and tests still print Ola. What is different in a @QuarkusTest?",
            "Tests run with their own profile.",
            "Tests use the test profile, so the value must come from %test rather than %dev.",
        ),
        "key_points": [
            "Quarkus does as much as possible at build time.",
            "@ApplicationScoped is the usual bean scope.",
            "@ConfigProperty reads one key; @ConfigMapping reads a group.",
            "%profile prefixes override per environment.",
            "CDI only injects into beans it created.",
        ],
        "questions": [
            ("What does Quarkus prepare at build time?", "The container wiring and much of the metadata", ["The HTTP responses", "The database rows", "The user sessions"], "Extensions generate bytecode and metadata during the build, which is why startup does not scan and reflect everything.", 0),
            ("Which scope keeps one bean instance for the whole application?", "@ApplicationScoped", ["@RequestScoped", "@Dependent", "@SessionScoped"], "It is the usual choice for stateless services; request-scoped beans are created per request instead.", 1),
            ("How do you read a single configuration key?", "@ConfigProperty(name = \"key\")", ["@Value(\"${key}\")", "System.getenv(\"key\")", "@Property(\"key\")"], "The Quarkus annotation injects the value and accepts a defaultValue for the missing case.", 2),
            ("What does the %dev prefix mean in application.properties?", "The value applies only in the dev profile", ["The value is a comment", "The value is required", "The value is a secret"], "Profile prefixes override the unprefixed default when that profile is active.", 3),
            ("What happens when you inject into an object created with new?", "The dependencies are null because CDI did not create it", ["The container injects anyway", "The build fails", "A proxy is generated"], "Injection happens during bean creation, so an object outside the container is just a plain instance.", 1),
            ("Why does a reflective library fail in a native build?", "The closed-world analysis cannot see the classes it needs", ["GraalVM has no JSON support", "Native images cannot use threads", "The JVM is not available"], "Native images require types to be known at build time, so an extension or explicit registration must declare them.", 2),
            ("What is a typed configuration mapping?", "An interface annotated with @ConfigMapping that groups a prefix", ["A Map read from the environment", "A properties file per class", "A @ConfigProperty on every field"], "It gives one validated object for a group of keys instead of scattering annotations across the code.", 3),
            ("Which command starts the live-reload dev mode?", "mvn quarkus:dev", ["mvn package", "java -jar app.jar", "mvn test"], "Dev mode watches the sources, recompiles and restarts the app so a change is visible on the next request.", 0),
        ],
    },
    {
        "title": "REST endpoints and data",
        "description": "Expose JSON endpoints and persist entities with Hibernate ORM.",
        "reading": [
            "RESTEasy Reactive maps @Path and @GET to methods that return objects serialised as JSON. The reactive engine runs on the event loop, so blocking database work must be marked with @Blocking or moved off it.",
            "Hibernate ORM with Panache (or the plain ORM) maps entities to tables. A repository or entity method runs inside a transaction, and the persistence context flushes the changes at commit.",
        ],
        "why": "The endpoint is only correct if the JSON shape, the status code and the transaction boundary agree. Getting the blocking model wrong also turns a fast service into one that stalls under load.",
        "use_cases": [
            ("JSON API", "@Path plus media type annotations produce a documented endpoint."),
            ("CRUD over an entity", "Panache removes most of the boilerplate for a small model."),
        ],
        "sections": [
            (
                "An endpoint with a path parameter",
                "The path parameter is bound by name; the result is serialised to JSON.",
                '''@Path("/items")
public class ItemResource {
    @GET
    @Path("/{id}")
    @Produces(MediaType.APPLICATION_JSON)
    public Item get(@PathParam("id") long id) {
        Item item = Item.findById(id);
        if (item == null) throw new NotFoundException();
        return item;
    }
}''',
                "GET /items/7  -> 200 {\"id\":7,\"name\":\"x\"}\nGET /items/99 -> 404",
            ),
            (
                "A write inside a transaction",
                "The method is transactional, so the insert commits when it returns.",
                '''@POST
@Transactional
@Consumes(MediaType.APPLICATION_JSON)
public Response create(Item item) {
    item.persist();
    return Response.created(URI.create("/items/" + item.id)).build();
}''',
                "POST /items -> 201 Created, Location: /items/8",
            ),
        ],
        "mistakes": [
            (
                "Doing blocking JDBC in a reactive endpoint",
                "The event loop is blocked and every concurrent request waits behind it.",
                "Annotate the method @Blocking or use the reactive SQL client.",
            ),
            (
                "Forgetting @Transactional on a write",
                "The persist call has no transaction and the change is never committed.",
                "Put @Transactional on the write path, usually the service method.",
            ),
        ],
        "challenge": (
            "Why is only one request served at a time?",
            "A reactive endpoint queries the database with Hibernate and the throughput collapses under two clients. What is happening?",
            "Check which thread the method runs on.",
            "The blocking query runs on the event loop; mark it @Blocking so it moves to a worker thread.",
        ),
        "key_points": [
            "@Path and @GET map the resource.",
            "@Produces selects JSON serialisation.",
            "@Blocking moves a method off the event loop.",
            "Writes need a transaction.",
            "A missing entity should raise 404, not return null.",
        ],
        "questions": [
            ("What does @Produces(MediaType.APPLICATION_JSON) declare?", "The response media type of the method", ["The request body type", "The database column type", "The cache policy"], "It tells the framework how to serialise the return value and what to advertise in Accept negotiation.", 0),
            ("Why mark a method @Blocking?", "It runs on a worker thread instead of the event loop", ["It makes the method transactional", "It caches the response", "It disables validation"], "Blocking work on the event loop stops every other request, so the annotation moves it to a pool.", 1),
            ("When is a persisted entity actually written?", "At transaction commit, or earlier on a flush", ["On the persist call", "When the response is sent", "At application shutdown"], "The persistence context batches changes and flushes them within the transaction boundary.", 2),
            ("What should an endpoint do when the entity does not exist?", "Throw an exception mapped to 404", ["Return null", "Return an empty 200", "Create a new row"], "A null body with 200 hides the problem; a 404 mapping is the contract.", 3),
            ("What does Item.findById(id) return when nothing matches?", "null", ["An empty entity", "An exception by default", "A proxy that loads later"], "Panache returns null, which is why the resource checks it and raises the not-found response.", 1),
            ("Why put @Transactional on the service rather than the resource?", "Several resource calls can compose into one transaction", ["The resource cannot be transactional", "It makes the endpoint faster", "Transactions require a service"], "A service boundary lets one unit of work call more than one repository and commit once.", 2),
            ("What does @Consumes declare?", "The media type the method accepts", ["The type it returns", "The security scheme", "The path prefix"], "It restricts and describes the request body, and a mismatch produces a 415 response.", 3),
            ("Which status fits a successful POST that creates a resource?", "201 with a Location header", ["200 with the body only", "204 with no body", "202 with a token"], "201 states that a resource was created and Location points at it.", 0),
        ],
    },
    {
        "title": "Panache and transactions",
        "description": "Write the queries that matter and keep the transaction boundary honest.",
        "reading": [
            "Panache offers two styles: an active-record entity that extends PanacheEntity, and a repository that implements PanacheRepository. Both generate the common operations from the entity fields.",
            "Queries are written in HQL or Panache's shorthand, such as list(\"price > ?1\", 10). Transactions are explicit with @Transactional, and a lazy association needs to be loaded while the transaction is still open.",
        ],
        "why": "Panache removes boilerplate, not the need to think about the query. An accidental N+1 or a lazy load outside the transaction are still the two failures that reach production.",
        "use_cases": [
            ("Small models", "An active-record entity keeps a simple CRUD service very short."),
            ("Complex queries", "HQL with a projection returns exactly the columns the screen needs."),
        ],
        "sections": [
            (
                "Shorthand queries",
                "The method name is the query; parameters are positional or named.",
                '''public class Item extends PanacheEntity {
    public String name;
    public double price;

    public static List<Item> cheaperThan(double max) {
        return list("price < ?1 order by name", max);
    }

    public static long countExpensive() {
        return count("price > ?1", 100);
    }
}''',
                "list(...) -> select ... where price < ? order by name",
            ),
            (
                "A projection instead of the entity",
                "Only the chosen fields are read, which avoids loading relations and columns nobody uses.",
                '''public record ItemSummary(long id, String name) {}

List<ItemSummary> page = Item
    .find("select i.id, i.name from Item i order by i.name")
    .project(ItemSummary.class)
    .page(0, 20)
    .list();''',
                "select i.id, i.name from Item i order by i.name limit 20",
            ),
        ],
        "mistakes": [
            (
                "Accessing a lazy relation after the transaction",
                "The proxy cannot initialise and throws LazyInitializationException.",
                "Load what the response needs inside the transaction, or use a fetch join or projection.",
            ),
            (
                "Calling persist without a transaction",
                "The change is never committed because there is no transaction to flush it.",
                "Wrap the write in @Transactional at the boundary that owns the unit of work.",
            ),
        ],
        "challenge": (
            "Why does the endpoint issue 21 queries?",
            "An endpoint lists 20 items and each has a lazy category; the log shows 21 selects. What is the cheapest fix that keeps the DTO?",
            "One query for the list, one per association.",
            "Use a fetch join or a projection that selects the category name in the same query.",
        ),
        "key_points": [
            "PanacheEntity gives active-record CRUD.",
            "PanacheRepository gives the repository style.",
            "Queries use HQL shorthand with parameters.",
            "project() maps rows to a DTO.",
            "Lazy data must load inside the transaction.",
        ],
        "questions": [
            ("What does extending PanacheEntity provide?", "Static CRUD and query helpers for that entity", ["A database connection", "A REST endpoint", "A transaction per call"], "The entity gains persist, findById, list and count without a handwritten repository.", 0),
            ("What does list(\"price < ?1\", 10) run?", "An HQL query with the parameter bound", ["A SQL string concatenated with 10", "A full table load then a filter", "A stored procedure"], "The shorthand is translated to HQL with a bind parameter, so the value is not interpolated into the query.", 1),
            ("What does .project(ItemSummary.class) do?", "Maps the selected columns into the record", ["Creates a database view", "Serialises the entity", "Caches the result"], "The projection fills the constructor from the selected expressions, which keeps the payload small.", 2),
            ("When must a lazy association be loaded?", "Before the transaction closes", ["Only in the controller", "After the response is serialised", "At startup"], "The persistence context is gone after the transaction, so the proxy cannot fetch anything.", 3),
            ("What happens to a write without @Transactional?", "Nothing is committed", ["It commits on the next read", "It commits at shutdown", "The build fails"], "Without a transaction there is no flush and no commit, so the change disappears with the context.", 1),
            ("Why prefer a projection for a list screen?", "Fewer columns and no accidental lazy loads", ["It bypasses validation", "It avoids transactions", "It makes the query cacheable"], "The SQL reads only what the screen needs, which removes the N+1 risk and the extra payload.", 2),
            ("Which annotation starts a transaction on a method?", "@Transactional", ["@TransactionalOnly", "@UnitOfWork", "@Commit"], "The interceptor begins the transaction before the method and commits or rolls back after it.", 3),
            ("What is the main cost of an N+1 query pattern?", "One round trip per row, which dominates latency", ["More memory in the JVM", "A larger entity model", "Slower builds"], "Each additional query costs a network round trip, so the total grows linearly with the result size.", 0),
        ],
    },
    {
        "title": "Testing with QuarkusTest",
        "description": "Start the app once, drive it with RestAssured and isolate the data.",
        "reading": [
            "@QuarkusTest boots the application before the tests and reuses it across classes. The test profile is active, so %test configuration applies and the injected beans are the real ones.",
            "RestAssured sends HTTP requests to the running test instance. Data isolation comes from a transaction per test, a separate schema or a container, and @TestTransaction rolls back automatically.",
        ],
        "why": "The test profile is the only cheap way to catch a wrong configuration key or a missing bean, and RestAssured verifies the JSON contract that the client depends on.",
        "use_cases": [
            ("Endpoint tests", "Given/When/Then over the real HTTP layer with the test profile."),
            ("Repository tests", "A transaction per test rolls back after each assertion."),
        ],
        "sections": [
            (
                "An HTTP test",
                "The body is checked with a JSON path rather than a string comparison.",
                '''@QuarkusTest
class ItemResourceTest {
    @Test
    void returns_404_for_unknown_item() {
        given()
            .when().get("/items/99")
            .then()
            .statusCode(404);
    }

    @Test
    void creates_an_item() {
        given().contentType(ContentType.JSON)
            .body("{\"name\":\"x\",\"price\":2.5}")
            .when().post("/items")
            .then().statusCode(201)
            .header("Location", containsString("/items/"));
    }
}''',
                "Two tests against the real endpoint",
            ),
            (
                "A transactional test",
                "The annotation wraps the test and rolls the data back afterwards.",
                '''@QuarkusTest
@TestTransaction
class ItemRepositoryTest {
    @Test
    void finds_cheap_items() {
        Item a = new Item(); a.name = "a"; a.price = 5; a.persist();
        assertEquals(1, Item.cheaperThan(10).size());
    }
}''',
                "The row is visible inside the test and gone after it",
            ),
        ],
        "mistakes": [
            (
                "Using the production profile in tests",
                "The suite reads real endpoints and real data, and a run can modify them.",
                "Keep the test profile active and point it at a test database.",
            ),
            (
                "Asserting on the whole JSON string",
                "Field order and formatting make the test fail for a harmless change.",
                "Assert specific fields with a JSON path or a DTO comparison.",
            ),
        ],
        "challenge": (
            "Why does the test see production data?",
            "A @QuarkusTest queries the same database as the running app. Which two settings explain it?",
            "Profile and datasource.",
            "The profile is not test and the datasource URL is not overridden, so %test values are missing or point at prod.",
        ),
        "key_points": [
            "@QuarkusTest boots the app once for the suite.",
            "The test profile drives which configuration wins.",
            "RestAssured asserts status, headers and JSON paths.",
            "@TestTransaction rolls back after each test.",
            "A separate datasource keeps tests away from real data.",
        ],
        "questions": [
            ("What does @QuarkusTest start?", "The application context before the tests", ["A new JVM per test method", "Only the REST layer", "A database container automatically"], "The app starts once and the test classes share it, which is why the suite is fast.", 0),
            ("Which profile is active in a @QuarkusTest?", "test", ["dev", "prod", "There is none"], "The test profile applies %test configuration, which is where the test database and the fakes belong.", 1),
            ("What does @TestTransaction do?", "Wraps the test in a transaction that rolls back", ["Commits the data for later tests", "Disables transactions", "Runs the test twice"], "The rollback leaves the database as it was, so tests do not depend on each other.", 2),
            ("Why assert with JSON paths instead of a full string?", "Field order and formatting do not break the test", ["JSON cannot be compared as a string", "It is faster", "It validates the schema"], "The path checks the value that matters and stays stable when the serialiser changes.", 3),
            ("What does given().when().get(...).then().statusCode(404) verify?", "The endpoint returns 404 for that request", ["The method throws", "The database is empty", "The route exists in the config"], "RestAssured performs the request and asserts the response, including the status.", 1),
            ("Why use a separate datasource for tests?", "A test run cannot modify or depend on production data", ["Tests are faster with another URL", "Quarkus requires it", "It enables transactions"], "Isolation is the point: the suite must be safe to run anywhere, at any time.", 2),
            ("What does a 415 response mean in an endpoint test?", "The request media type is not accepted", ["The body was too large", "The user is not authenticated", "The route does not exist"], "The server rejects the content type, which usually means a missing Content-Type header in the test.", 3),
            ("Which assertion proves a creation endpoint is right?", "Status 201 plus a Location header", ["Status 200 plus a non-empty body", "Status 204 only", "A log line"], "201 and Location are the contract of a creation; a 200 passes without proving anything about the resource.", 0),
        ],
    },
    {
        "title": "Dev mode, health and native builds",
        "description": "Iterate with live reload, expose health checks and understand the native trade-offs.",
        "reading": [
            "Dev mode recompiles on change and restarts in milliseconds, which keeps the feedback loop short. Continuous testing runs the affected tests in the background while you edit.",
            "The health extension exposes /q/health/live and /q/health/ready, and metrics come from Micrometer. A native build with GraalVM or Mandrel removes the JVM, so startup and memory drop while build time and constraints grow.",
        ],
        "why": "Quarkus exists to run well in containers: fast startup, low memory and a readiness signal an orchestrator can trust. Those three properties are the reason to accept the native build constraints.",
        "use_cases": [
            ("Kubernetes probes", "liveness and readiness are separate so a slow dependency does not restart the pod."),
            ("Serverless", "A native image starts before the platform timeout."),
        ],
        "sections": [
            (
                "A custom readiness check",
                "The check reports a dependency the app needs before serving traffic.",
                '''@Readiness
@ApplicationScoped
public class DatabaseHealth implements HealthCheck {
    @Inject DataSource dataSource;

    @Override
    public HealthCheckResponse call() {
        try (Connection c = dataSource.getConnection()) {
            return HealthCheckResponse.up("database");
        } catch (SQLException e) {
            return HealthCheckResponse.down("database");
        }
    }
}''',
                "GET /q/health/ready -> 200 {\"status\":\"UP\",\"checks\":[{\"name\":\"database\",...}]}",
            ),
            (
                "A native build",
                "The same code is compiled ahead of time; the artifact needs no JVM.",
                "./mvnw package -Dnative\n./target/app-runner",
                "Started in 0.021s (native) versus 0.9s (JVM)",
            ),
        ],
        "mistakes": [
            (
                "Using liveness for a dependency",
                "A failing database restarts every pod in a loop instead of waiting.",
                "Report dependency problems as readiness and keep liveness about the process itself.",
            ),
            (
                "Expecting every library to work natively",
                "Reflection, dynamic proxies and resources must be known at build time.",
                "Prefer extensions, and register reflection or resources when a library needs it.",
            ),
        ],
        "challenge": (
            "Which probe should fail?",
            "The database is down for two minutes. Should liveness or readiness report the failure, and why?",
            "One probe restarts, the other removes traffic.",
            "Readiness: the pod is alive but cannot serve, so the orchestrator stops sending requests and does not restart it.",
        ),
        "key_points": [
            "Dev mode reloads on change and can run tests continuously.",
            "Health has separate liveness and readiness checks.",
            "Readiness reflects dependencies; liveness reflects the process.",
            "Native builds trade build time and reflection freedom for startup and memory.",
            "Metrics come from the Micrometer extension.",
        ],
        "questions": [
            ("What does dev mode do on a source change?", "Recompiles and restarts the app quickly", ["Rebuilds the native image", "Restarts the database", "Clears the tests"], "The build is incremental and the restart is measured in milliseconds, which keeps the inner loop short.", 0),
            ("Which endpoint reports readiness?", "/q/health/ready", ["/health", "/q/ready", "/metrics/ready"], "The SmallRye Health extension exposes liveness and readiness under /q/health, and readiness is the one for dependencies.", 1),
            ("Why should a database failure not fail liveness?", "The orchestrator would restart a healthy process in a loop", ["Liveness cannot query a database", "Readiness would stop working", "It hides the error"], "The process is fine; it just cannot serve yet, which is exactly what readiness communicates.", 2),
            ("What does a native build remove?", "The need for a JVM at runtime", ["The HTTP layer", "The database driver", "The configuration files"], "The image contains the compiled application and a small runtime, so startup and memory drop substantially.", 1),
            ("What is the main cost of a native build?", "Longer build time and limited dynamic behaviour", ["Lower throughput", "No JSON support", "No transactions"], "Ahead-of-time compilation is slow and needs closed-world knowledge, so reflection must be declared.", 2),
            ("Which extension provides metrics?", "Micrometer", ["SmallRye Health", "Hibernate ORM", "RESTEasy"], "Micrometer collects the metrics and exposes them in the format the monitoring system expects.", 3),
            ("What is the benefit of continuous testing in dev mode?", "Affected tests run while you edit, without leaving the loop", ["It replaces CI", "It runs the native build", "It deploys to production"], "The feedback arrives before the commit, which is when a regression is cheapest to fix.", 3),
            ("What should the readiness check report when a dependency is down?", "DOWN, so traffic is not routed to the pod", ["UP, to keep the pod alive", "An exception", "An empty response"], "Readiness is the signal the orchestrator uses to add or remove the pod from the load balancer.", 0),
        ],
    },
]
