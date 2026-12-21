Purpose: detect the architectural mistakes Spec §8 warns against, and classify code into layers using a single testability question.

# Anti-patterns and layer distinctions

Read this when classifying modules into layers (procedure step 4) and when checking for anti-patterns (step 6). The searches below are starting points written for a generic `grep -rn`; adapt the patterns to the project's languages and exclude vendored, generated and dependency directories. A hit is a lead. Confirm it by reading the code before you record it as a weakness, and cite the file and symbol.

## Contents

1. The layer test
2. Layer distinctions
3. Anti-patterns from Spec §8, with detection
4. Recording findings

## 1. The layer test

Ask of every module that contains a business decision:

> Can this be unit-tested without a database, API account or network?

If yes, the business logic is separated from infrastructure. If no, find out what it needs and why. The answer usually locates the boundary that is missing: the import that should be a port, the constructor that should receive a dependency, or the configuration lookup that should happen in bootstrap. Spec §8 states the principle: business logic should not need a production database, API account or external service merely to be tested.

## 2. Layer distinctions

Use these where they are meaningful for the project. A small codebase may have only two or three of them, and that is fine.

| Layer | Holds | Passes the layer test? | Smell when it contains |
|-------|-------|------------------------|------------------------|
| Domain | Business concepts, behaviour, decisions, invariants | Always | Database drivers, HTTP types, framework annotations, environment lookups, clocks read directly |
| Application | Use cases, coordination of business operations, transaction and workflow boundaries | Yes, with fakes for ports | Raw SQL, SDK calls, request or response objects from a web framework |
| Ports | Business-oriented contracts for required capabilities ("load customer records") | Not code to test; contracts only | Technology words in the name (`PostgresX`, `S3Y`), methods mirroring a vendor API |
| Adapters | Databases, filesystems, external APIs, messaging, framework integrations | No; tested by integration or contract tests | Business decisions (discount rules, eligibility checks) |
| Transformations | Parsing, cleaning, normalisation, validation, conversion | Always; ideal for property-based tests | Network calls, file writes, logging of business outcomes as the only result |
| Bootstrap | Configuration loading, dependency creation, connection setup, resource initialisation, start-up | No; checked by a start-up smoke test | Business rules, branching on customer data |

A quick way to classify an unfamiliar file: list its imports. Imports of drivers, SDKs, HTTP clients or the filesystem put it in adapters or bootstrap, whatever folder it sits in.

## 3. Anti-patterns from Spec §8, with detection

### 3.1 A pattern mandated without justification

Looks like: every module has the same layers whether it needs them or not; an ADR or README says "we use X" with no stated problem.
Detect: compare the number of files per feature with the number of business rules in it. Search documents for pattern names (`hexagonal`, `clean architecture`, `DDD`, `CQRS`) and check whether each mention cites a reason.

### 3.2 Microservices where a modular application is sufficient

Looks like: several services that deploy together, share one database, call each other synchronously for every request, or are owned by the same small team.
Detect: count deployable units in build and deployment files; search for one database connection string or schema referenced from several services; search for service-to-service HTTP calls in request paths (`grep -rnE "http://(localhost|[a-z-]+-service)"`).

### 3.3 An interface for every function

Looks like: each class has a matching interface with exactly one implementation and no test double; interface names are the class name with a prefix or suffix.
Detect: search for interface or trait declarations (`grep -rnE "^\s*(export )?(interface|trait|protocol) "`), then count implementations per interface. One implementation and no fake in tests means the interface is probably ceremony.

### 3.4 Domain models used to store unrelated utility functions

Looks like: an entity type that also formats dates, builds URLs, parses CSV or wraps logging.
Detect: list the methods on each domain type and ask whether each one expresses a business rule of that concept. Search domain folders for formatting and I/O helpers (`grep -rnE "format|toJson|to_json|parse|url|log" <domain dir>`).

### 3.5 Object-oriented design forced onto a naturally functional problem

Looks like: a data pipeline expressed as `Manager`, `Processor` and `Handler` classes with one method each and mutable fields used to pass values between steps.
Detect: search for classes with a single public method named `run`, `process`, `execute` or `handle`; look for fields assigned in one method and read in the next instead of being returned.

### 3.6 Wrappers that only rename an existing operation

Looks like: `def save(self, x): return self.db.insert(x)`, or a service method that forwards to a repository method of the same meaning with no added rule, validation or boundary.
Detect: search for functions whose body is a single call with the same arguments. Many languages allow a multi-line search; otherwise sample functions in service or helper modules and read them.

### 3.7 Generic utility modules with unrelated responsibilities

Looks like: `utils`, `helpers`, `common`, `misc`, `shared` or `lib` modules that grow without limit and are imported from everywhere.
Detect: `find . -iname "*util*" -o -iname "*helper*" -o -iname "*common*" -o -iname "*misc*"`, then count the distinct business concepts each one touches and how many modules import it. A high count on both means it has become a hidden dependency hub.

### 3.8 A repository or adapter constructor that silently performs infrastructure setup

Looks like: creating a repository opens a connection pool, runs migrations, creates tables or buckets, or reads environment variables.
Detect: read constructors and initialisers in persistence code; search them for `connect`, `migrate`, `CREATE TABLE`, `create_bucket`, environment lookups (`getenv`, `process.env`, `os.environ`, `Environment.GetEnvironmentVariable`).

### 3.9 Business logic that needs real infrastructure to test

Looks like: tests for a business rule start a database container, need an API key, or are skipped in CI "because they need the network".
Detect: search test files for connection strings, network hosts, real credentials placeholders and skip markers that mention a service; search domain code for driver and SDK imports. Apply the layer test from section 1.

### 3.10 Infrastructure language leaking out of adapters

Looks like: SQL strings, HTTP status codes, queue names or vendor error types inside domain or application code. Spec §8 prefers substantial SQL in named query files where the project's tooling supports it.
Detect: `grep -rniE "select .* from |insert into |update .* set " <domain and application dirs>`; search for vendor SDK exception types caught in business code.

### 3.11 Refactoring during assessment

Looks like: an assessment report that also lists "files changed".
Detect: check version-control status before finishing. The assessment changes only documentation under `docs/architecture/`.

## 4. Recording findings

For each confirmed anti-pattern, write in the weaknesses section of `docs/architecture/overview.md`:

- What: the anti-pattern name from this file.
- Where: file and symbol.
- Evidence: the search or reading that confirmed it.
- Business risk: which flow or requirement it endangers, and how.
- Recommendation: the smallest change that removes the risk, or "accept" with a reason.

A finding with no business risk attached belongs in "changes that are unnecessary", not in the priority list.
