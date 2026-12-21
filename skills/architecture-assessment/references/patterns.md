Purpose: decide when each architectural pattern named in Spec §8 is justified for this project, and when it is not.

# Architectural patterns: when they pay for themselves

Read this when step 5 of the architecture-assessment procedure suggests a pattern might help. Every pattern below has a cost: more files, more indirection, more to learn. Recommend one only when the evidence in the project shows the problem it solves. "Not justified here" is a normal conclusion.

Examples are two lines each, in two different ecosystems, to show the shape of the idea. They are not templates to copy; follow the project's own idioms.

## Contents

1. Domain-driven design
2. Ports and adapters
3. Repository
4. Dependency inversion
5. Functional core, imperative shell
6. Modular monolith
7. Composition root
8. Explicit configuration
9. Idempotency
10. Immutability

## 1. Domain-driven design

Domain-driven design (DDD) means modelling code on the business's own concepts and vocabulary, and drawing module boundaries around business capabilities.

Justified when: the business rules are rich and change often; domain experts use precise terms the code does not yet reflect; several teams or modules disagree about what a word means.
Not justified when: the application is mostly create-read-update-delete over a schema, a thin integration, or a data pipeline with few decisions. Take the vocabulary (it is almost always worth it) and skip the heavier building blocks.

Python:
```python
class Invoice:
    def is_overdue(self, today: date) -> bool: return self.balance > 0 and today > self.due_date
```
Go:
```go
type Invoice struct{ Balance Money; DueDate time.Time }
func (i Invoice) IsOverdue(today time.Time) bool { return i.Balance.Positive() && today.After(i.DueDate) }
```

## 2. Ports and adapters

A port is a business-oriented contract that names a capability the application needs ("load customer records"). An adapter implements that contract with a real technology (a database, an HTTP API, a file).

Justified when: business logic currently imports infrastructure; the same capability has, or will soon have, two implementations (production and test fake, or two vendors); tests need a database or network to check a business rule.
Not justified when: there is one implementation, no testing pain, and no realistic second one. A port with one adapter and no test double is ceremony.

TypeScript:
```ts
interface CustomerDirectory { findByEmail(email: string): Promise<Customer | undefined> }
class PostgresCustomerDirectory implements CustomerDirectory { /* SQL lives here */ }
```
Java:
```java
public interface PaymentGateway { SettlementResult settle(ApprovedTransaction tx); }
public final class HttpPaymentGateway implements PaymentGateway { /* HTTP client lives here */ }
```

## 3. Repository

A repository presents stored business objects as if they were an in-memory collection, hiding how they are persisted.

Justified when: business code builds queries inline; the same aggregate is loaded and saved from many places; tests need to swap storage.
Not justified when: the project already uses a data-access layer that plays this role well, or the code is reporting and analytics where raw queries are clearer. Never let a repository constructor open connections, run migrations or create tables (Spec §8); that belongs in bootstrap.

Rust:
```rust
trait OrderRepository { fn find(&self, id: OrderId) -> Result<Option<Order>, StoreError>; fn save(&self, o: &Order) -> Result<(), StoreError>; }
struct SqlOrderRepository { pool: Pool } // pool is created by the composition root, not here
```
C#:
```csharp
public interface IOrderRepository { Task<Order?> FindAsync(OrderId id); Task SaveAsync(Order order); }
public sealed class SqlOrderRepository(DbConnectionFactory factory) : IOrderRepository { /* queries */ }
```

## 4. Dependency inversion

High-level policy depends on abstractions it owns; low-level detail implements them. The dependency arrow points from infrastructure toward the business, not the other way round.

Justified when: the import graph shows domain or application code importing drivers, SDKs or framework types; changing a vendor would force edits to business rules.
Not justified when: the "abstraction" would be owned by the infrastructure side anyway, or the code is a small script with no business layer.

Go:
```go
type Clock interface{ Now() time.Time }  // declared in the domain package that needs it
func ChargeLateFee(inv Invoice, c Clock) Money { if inv.IsOverdue(c.Now()) { return inv.LateFee() }; return Zero }
```
TypeScript:
```ts
export type SendReceipt = (receipt: Receipt) => Promise<void>;  // owned by the application layer
export async function completePurchase(order: Order, send: SendReceipt) { await send(order.toReceipt()); }
```

## 5. Functional core, imperative shell

Keep decisions in pure functions (same input, same output, no side effects) and push input/output to a thin outer shell that calls them.

Justified when: business rules are tangled with I/O and hard to test; the problem is naturally a transformation (parse, validate, compute, emit); determinism matters for audit or replay.
Not justified when: the language or team strongly favours another style and the current code is already testable. Do not force an object-oriented design onto a functional problem, or the reverse (Spec §8).

Python:
```python
def remaining_budget(limit: Decimal, spent: list[Decimal]) -> Decimal: return limit - sum(spent, Decimal(0))
budget = remaining_budget(config.limit, ledger.load_spend(month))  # shell does I/O, core decides
```
Rust:
```rust
fn eligible(c: &Customer, today: NaiveDate) -> bool { c.verified && c.age_on(today) >= 18 }
let ok = eligible(&store.load(id)?, clock.today()); // shell loads, core decides
```

## 6. Modular monolith

One deployable application, internally divided into modules with explicit public interfaces and enforced import rules.

Justified when: the code has grown past a single obvious module and boundaries are leaking, but there is no independent scaling, deployment or team-ownership need for separate services. This is the default alternative to microservices (Spec §8).
Not justified when: the application is small enough that a flat package layout is clear, or genuine independent deployment needs are evidenced (then record that evidence in an ADR).

Java:
```java
module billing { exports com.example.billing.api; requires ledger; }  // internal packages stay hidden
// ledger cannot import billing internals; the compiler enforces the boundary
```
Go:
```go
// billing/internal/... is importable only from billing/...
import "example.com/app/billing"  // other modules see only the public package
```

## 7. Composition root

One place, near the entry point, creates concrete dependencies (connections, clients, repositories) and passes them inward.

Justified when: objects create their own dependencies deep inside business code; configuration is read from many places; tests cannot replace a dependency without patching globals.
Not justified when: a framework already provides a well-used dependency container; use it consistently rather than adding a second mechanism.

C#:
```csharp
var repo = new SqlOrderRepository(new DbConnectionFactory(config.Database));
var app = new PlaceOrder(repo, new SystemClock());  // only Program.cs knows concrete types
```
TypeScript:
```ts
const directory = new PostgresCustomerDirectory(createPool(config.database));
const server = buildServer({ registerCustomer: makeRegisterCustomer(directory) });
```

## 8. Explicit configuration

Configuration is loaded once, validated at start-up, and passed as a typed value. Code does not read environment variables or files ad hoc.

Justified when: environment lookups are scattered; defaults differ between call sites; a missing value fails late, in the middle of a business operation.
Not justified when: a tiny tool has two settings read in one place. Do not build a configuration framework for it.

Rust:
```rust
#[derive(Deserialize)] struct Settings { database_url: String, max_retries: u8 }
let settings: Settings = load_and_validate("config.toml")?; // fails at start-up, not mid-request
```
Kotlin:
```kotlin
data class Settings(val apiBaseUrl: URI, val timeout: Duration)
val settings = Settings.fromEnvironment().also { it.validate() }
```

## 9. Idempotency

An idempotent operation produces the same outcome whether it runs once or several times with the same input. It is what makes retries safe.

Justified when: the operation has external side effects (payments, messages, writes to another system) and can be retried by a user, a queue, a scheduler or a crash recovery. This is usually a must, not an option.
Not justified when: the operation is a pure read. Even then, check that "read" endpoints do not hide writes.

TypeScript:
```ts
const existing = await receipts.findByRequestId(req.id);
if (existing) return existing;  // retry returns the first outcome instead of charging again
```
Ruby:
```ruby
attempt = Attempt.find_or_create_by!(idempotency_key: key)
return attempt.result if attempt.completed?
```

## 10. Immutability

Values do not change after creation; an update produces a new value.

Justified when: shared mutable state causes ordering bugs; values cross threads or async boundaries; audit requires knowing exactly what a value was at a point in time.
Not justified when: the hot path is performance-critical and profiling shows copying cost, or the language makes immutability awkward and the mutable code is already well contained.

Kotlin:
```kotlin
data class Quote(val amount: Money, val expiresAt: Instant)
val renewed = quote.copy(expiresAt = quote.expiresAt.plus(Duration.ofDays(7)))
```
C#:
```csharp
public sealed record Quote(Money Amount, DateTimeOffset ExpiresAt);
var renewed = quote with { ExpiresAt = quote.ExpiresAt.AddDays(7) };
```

## Recording a recommendation

When you recommend one of these patterns, write an ADR from `templates/architecture-decision.md` that names the evidenced problem, the option chosen, at least one cheaper alternative and the do-nothing option.
