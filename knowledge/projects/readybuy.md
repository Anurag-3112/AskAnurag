
# ReadyBuy — Enterprise MERN E-Commerce Platform

## 1. Project Overview

ReadyBuy is an enterprise-style full-stack e-commerce application built using the MERN stack.

It provides an end-to-end shopping experience for customers and a comprehensive administrative interface for managing products, orders, coupons, inventory, users, and business analytics.

The project was initially developed as a feature-rich e-commerce application and subsequently evolved toward a more reliable backend architecture.

The newer ReadyBuy 2.0 development focuses on deeper backend engineering problems, particularly:

- Inventory reservation.
- Concurrent stock management.
- Order processing.
- Payment verification.
- Idempotency.
- Transactional outbox.
- Asynchronous messaging.
- Failure recovery.
- Automated testing.

ReadyBuy is Anurag Kumar's strongest documented backend and scalable-systems project.

### Project Classification

- Project type: Full-stack e-commerce application.
- Architecture: MERN.
- Primary engineering focus: Backend development.
- Additional focus: Distributed systems and reliability engineering.
- Development approach: Incremental implementation and testing.

---

## 2. Technology Stack

### Frontend

- React.js
- JavaScript
- HTML5
- CSS3
- Bootstrap
- React Query

### Backend

- Node.js
- Express.js
- REST APIs
- Middleware
- JWT authentication

### Database

- MongoDB
- Mongoose

### Caching

- Redis

### Asynchronous Processing

- RabbitMQ

### Authentication and Security

- JSON Web Tokens
- Role-Based Access Control

### Payments

- Razorpay

### File and Media Storage

- Cloudinary

### Infrastructure and Development

- Docker
- Git
- GitHub
- Postman
- Vitest for newer backend test suites

Note: The newer ReadyBuy 2.0 backend uses a more modular implementation. The technology list represents the documented project stack and development context, not a claim that every component is used by every module.

---

## 3. Original Project Features

### 3.1 Customer Functionality

ReadyBuy provides a complete customer shopping journey.

Documented functionality includes:

1. Customer registration.
2. Customer login.
3. Product browsing.
4. Category-based navigation.
5. Product search.
6. Cart management.
7. Coupon application.
8. Checkout.
9. Order placement.
10. Order history.

The customer-facing application supports a product catalog containing more than 200 products.

### 3.2 Administrative Functionality

ReadyBuy contains more than 10 administrative modules.

Documented management areas include:

- Products.
- Categories.
- Users.
- Orders.
- Coupons.
- Inventory.
- Sales analytics.
- Revenue analytics.
- Inventory analytics.

Administrative functionality includes CRUD operations, pagination, search, and filtering.

### 3.3 Product Management

Administrators can manage product information.

Typical product-management responsibilities include:

- Product creation.
- Product retrieval.
- Product updates.
- Product deletion.
- Category association.
- Product listing.

The newer inventory implementation introduces additional stock-management requirements, particularly stock tracking for individual sizes.

### 3.4 Order Management

The application supports customer order placement and order history.

The newer backend development strengthens order processing by separating order creation, payment confirmation, inventory reservation, and fulfillment responsibilities.

### 3.5 Coupon Management

The administrative application includes coupon management.

The customer shopping journey also includes coupon application during checkout.

Do not assume specific discount types, stacking policies, or expiration rules unless supported by the actual implementation.

---

# PART 2: BACKEND ARCHITECTURE

## 4. Repository-Service-Controller Architecture

### Implementation Status: IMPLEMENTED

ReadyBuy uses a Repository-Service-Controller architecture.

The primary objective is to separate HTTP request handling, business logic, and database operations.

### 4.1 Routes

Routes define API endpoints and connect incoming requests to the appropriate middleware and controller.

Responsibilities:

- Define endpoint paths.
- Associate HTTP methods.
- Apply required middleware.
- Forward requests to controllers.

### 4.2 Controllers

Controllers handle HTTP-level responsibilities.

Responsibilities:

- Read request parameters.
- Extract request body data.
- Access authenticated user information.
- Invoke service functions.
- Return HTTP responses.

Controllers should not contain large amounts of business logic.

### 4.3 Services

Services contain application-specific business rules.

Examples include:

- Product operations.
- Cart operations.
- Coupon application.
- Order creation.
- Payment verification.
- Inventory reservation.

The service layer coordinates operations across repositories and other application components.

### 4.4 Repositories

Repositories encapsulate database access.

Responsibilities include:

- Finding records.
- Creating records.
- Updating records.
- Deleting records.
- Performing database queries.

### 4.5 Models

Mongoose models represent database documents and define schema-related behavior.

They support data validation and structured database interaction.

### 4.6 Request Lifecycle

A typical request follows this structure:

Client
  |
  v
Express Router
  |
  v
Middleware
  |
  v
Controller
  |
  v
Service
  |
  v
Repository
  |
  v
MongoDB
  |
  v
Response

### 4.7 Benefits

This architecture provides:

- Separation of concerns.
- Better maintainability.
- Reusable business logic.
- Easier testing.
- Clearer database access boundaries.
- More organized module development.

### Interview Explanation

"I structured the ReadyBuy backend using a Repository-Service-Controller architecture. Routes handle endpoint definitions, controllers manage HTTP requests and responses, services contain business logic, and repositories handle database operations. This separation makes the application easier to maintain, test, and extend."

---

# PART 3: DATABASE AND DATA MODELING

## 5. MongoDB and Mongoose

### Implementation Status: IMPLEMENTED

MongoDB is the primary database used by ReadyBuy.

Mongoose is used for schema-based modeling and database interaction.

The application stores information associated with:

- Users.
- Products.
- Categories.
- Carts.
- Orders.
- Coupons.
- Inventory.
- Payments.
- Other application modules.

The exact fields and relationships should be taken from the current source code when answering schema-specific questions.

### 5.1 Schema Design

Database schema design determines how application information is represented.

Important considerations:

- Required fields.
- Data types.
- Validation.
- References.
- Embedded documents.
- Indexing.
- Query patterns.
- Update frequency.

### 5.2 Data Relationships

MongoDB supports embedded documents and references.

The appropriate choice depends on how related data is accessed and updated.

### 5.3 Indexing

Indexes improve the efficiency of database queries.

They are especially relevant for frequently queried fields and application filtering operations.

However, indexes require storage and introduce write-maintenance overhead.

Index selection should be based on actual query patterns.

### 5.4 Transactions

MongoDB transactions support atomic execution of related database operations.

They are particularly important when multiple documents must be updated consistently.

ReadyBuy 2.0 uses MongoDB transaction-based operations in parts of the inventory lifecycle.

---

# PART 4: AUTHENTICATION AND AUTHORIZATION

## 6. JWT Authentication

### Implementation Status: IMPLEMENTED

ReadyBuy uses JWT-based authentication.

The authentication workflow is:

1. Customer submits login credentials.
2. Backend validates the credentials.
3. Backend generates a JWT.
4. Client receives the authentication token through the configured mechanism.
5. Client sends the token with protected API requests.
6. Authentication middleware verifies the token.
7. Backend identifies the authenticated user.
8. The request proceeds if authentication succeeds.

### Important Concepts

- Token generation.
- Token verification.
- Token expiration.
- Protected routes.
- Authentication middleware.

Do not assume a specific refresh-token or cookie-storage implementation without checking the current source code.

## 7. Role-Based Access Control

### Implementation Status: IMPLEMENTED

ReadyBuy uses role-based access control to distinguish customer and administrator permissions.

Customer operations include shopping-related functionality.

Administrative operations include management of:

- Products.
- Categories.
- Orders.
- Coupons.
- Users.
- Inventory.
- Analytics.

Authentication determines the identity of the requester.

Authorization determines whether that requester is allowed to perform the operation.

---

# PART 5: REDIS CACHING

## 8. Redis Integration

### Implementation Status: IMPLEMENTED

Redis is integrated into ReadyBuy to cache frequently accessed application information.

Documented caching areas include:

- Products.
- Categories.
- Cart-related data.

### 8.1 Why Redis?

MongoDB is the primary persistent database.

However, repeatedly retrieving frequently requested information from the database can increase database load.

Redis provides an in-memory caching layer.

This can reduce repeated database queries and improve response times.

### 8.2 Cache-Aside Pattern

ReadyBuy uses cache-oriented application logic.

The cache-aside workflow is:

1. Client requests information.
2. Backend checks Redis.
3. If the information exists, return cached data.
4. If the information is missing, query MongoDB.
5. Store the retrieved information in Redis.
6. Return the response.

Cache hit:

Request -> Redis -> Cached Data -> Response

Cache miss:

Request -> Redis
        -> MongoDB
        -> Redis
        -> Response

### 8.3 TTL

Time To Live determines how long a cached entry remains valid.

TTL prevents cached entries from remaining indefinitely.

### 8.4 Cache Invalidation

Cache invalidation is an important part of the ReadyBuy implementation.

Consider a product update:

1. Administrator updates product information.
2. Backend validates the incoming data.
3. Database update takes place.
4. Dependent cache entries must be invalidated.
5. Future requests retrieve updated information.

If invalidation does not happen, customers may receive stale product information.

### 8.5 Cache Invalidation Strategy

The documented approach includes removing product-dependent cached keys after administrative updates.

The objective is to prevent stale values such as outdated prices or product information from being returned.

### 8.6 Interview Explanation

"I used Redis in ReadyBuy to cache frequently accessed product-, category-, and cart-related information. I also worked on cache invalidation. For example, when an administrator updates a product, the corresponding dependent cache entries need to be deleted so subsequent requests retrieve the updated information instead of stale data."

### 8.7 Engineering Trade-Offs

Benefits:

- Lower repeated database load.
- Faster cache hits.
- Improved application responsiveness.

Challenges:

- Cache invalidation.
- Stale data.
- Cache misses.
- TTL selection.
- Redis availability.

Redis does not replace MongoDB as the primary persistent database.

---

# PART 6: ASYNCHRONOUS PROCESSING

## 9. RabbitMQ Integration

### Implementation Status: IMPLEMENTED

RabbitMQ is integrated into ReadyBuy for asynchronous messaging.

The purpose is to decouple message-producing application operations from downstream processing.

### 9.1 Basic Architecture

Producer
   |
   v
RabbitMQ
   |
   v
Queue
   |
   v
Consumer
   |
   v
Processing

### 9.2 Producer

The producer publishes messages to RabbitMQ.

It does not need to perform every downstream task synchronously.

### 9.3 Queue

The queue holds messages until consumers process them.

### 9.4 Consumer

The consumer receives messages and performs the corresponding processing operation.

### 9.5 Benefits

- Decoupled application components.
- Asynchronous processing.
- Independent consumer execution.
- Buffering of work.
- Better separation of responsibilities.

### 9.6 Reliability Considerations

Message-based systems require additional reliability mechanisms.

Important concepts include:

- Acknowledgment.
- Retries.
- Duplicate messages.
- Idempotent consumers.
- Connection recovery.
- Channel recovery.
- Dead-letter handling.

These concepts are part of the newer ReadyBuy engineering work and should not all be described as completed functionality.

---

# PART 7: READYBUY 2.0 — ADVANCED BACKEND ENGINEERING

## 10. ReadyBuy 2.0 Overview

ReadyBuy 2.0 represents the newer backend development direction.

The focus has moved beyond adding application features toward solving correctness and reliability problems.

The major engineering areas are:

1. Inventory reservation.
2. Order processing.
3. Payment integration.
4. Transactional outbox.
5. Asynchronous event publishing.
6. Idempotency.
7. Concurrency control.
8. Failure recovery.
9. Automated testing.

The central engineering concern is maintaining consistent application state across inventory, orders, payments, and asynchronous processing.

---

# PART 8: INVENTORY RESERVATION ENGINE

## 11. Inventory Reservation

### Implementation Status: IMPLEMENTED AND TESTED CORE FUNCTIONALITY

One important improvement in ReadyBuy 2.0 is the introduction of inventory reservation.

A basic inventory system can reduce stock when an order is placed.

However, e-commerce checkout involves multiple stages.

An order may be created before payment is completed.

If stock is permanently reduced at the wrong stage, unsuccessful payments or abandoned checkouts can create inventory inconsistencies.

Inventory reservation addresses this problem.

### 11.1 Why Reservation Is Needed

Consider a product with one remaining unit.

Two customers attempt to purchase it.

Without concurrency protection, both requests might read the same stock value and attempt to purchase the same unit.

This creates an overselling risk.

A reservation system temporarily allocates inventory to an order.

The reserved inventory is either:

- Committed when the order is confirmed.
- Released when the order cannot proceed.
- Restored when an eligible reservation expires.

### 11.2 Inventory by Product Size

The inventory model was changed from a single stock counter per product to per-size stock.

The documented structure is conceptually:

Product
  |
  +-- Size: S
  |      |
  |      +-- Stock
  |
  +-- Size: M
  |      |
  |      +-- Stock
  |
  +-- Size: L
         |
         +-- Stock

Example:

    {
        "sizes": [
            {
                "name": "S",
                "stock": 5
            },
            {
                "name": "M",
                "stock": 3
            },
            {
                "name": "L",
                "stock": 2
            }
        ]
    }

This example illustrates the documented per-size inventory structure.

The numbers are illustrative, not actual project inventory values.

### 11.3 Reservation Lifecycle

The reservation lifecycle includes:

1. Reserve.
2. Commit.
3. Release.
4. Expiration.

#### Reserve

Temporarily allocates available stock to an order.

The operation must prevent multiple orders from reserving more inventory than is available.

#### Commit

Finalizes a valid reservation.

The committed inventory is no longer available for another order.

#### Release

Returns reserved inventory to available stock when the reservation is released.

#### Expiration

An expired reservation must be handled so that its reserved stock can become available again.

### 11.4 Reservation State

The implementation includes lifecycle states such as:

- RESERVED.
- COMMITTED.
- RELEASED.
- EXPIRED.

These states distinguish temporary allocation from finalization and release.

### 11.5 Idempotent Reservation Operations

Reservation operations must be safe against repeated execution.

For example, if the same order attempts to reserve inventory more than once, the operation must not reserve the same items repeatedly.

The implementation includes same-order idempotency checks.

### 11.6 Atomicity and Concurrency

Inventory updates must be protected against concurrent requests.

For example:

Initial stock = 1

Request A attempts reservation.

Request B attempts reservation.

Expected result:

Only one reservation succeeds.

The other request must not reserve unavailable inventory.

The implementation includes concurrency protection to prevent overselling of the final available unit.

### 11.7 Reservation Expiration

Reservations have a limited validity period.

The checkout flow uses a 10-minute reservation TTL in the documented implementation.

When a reservation expires, its inventory should be restored.

Expiration must also be idempotent so that repeated cleanup does not restore the same stock multiple times.

### 11.8 Reservation Testing

The documented reservation test suite passed 12 tests.

Coverage included:

1. Reserving inventory for a selected size.
2. Rejecting unavailable inventory.
3. Rolling back failed reservation operations.
4. Same-order reservation idempotency.
5. Preventing overselling under competing requests for the last unit.
6. Committing reservations.
7. Releasing reservations.
8. Ensuring commit and release operations do not apply twice.
9. Expiration and stock restoration.

These are categories of verified test behavior; they are not nine separate test-suite counts.

The test results establish the tested reservation behavior, not proof of unlimited production concurrency or deployment-scale reliability.

### 11.9 Interview Explanation

"I improved ReadyBuy's inventory management by moving from a single product-level stock counter to per-size inventory tracking. I implemented a reservation lifecycle with reserve, commit, release, and expiration operations. This is important because inventory should not be permanently consumed simply because a customer starts checkout. I also added idempotency and concurrency protection to prevent duplicate reservations and overselling."

---

## 12. Order Processing

### Implementation Status: PARTIALLY IMPLEMENTED; CONTINUING DEVELOPMENT

The newer ReadyBuy backend separates order creation from final order fulfillment.

The checkout flow involves:

- Creating a pending order.
- Reserving inventory.
- Initiating payment where applicable.
- Confirming the order.
- Finalizing inventory.
- Completing fulfillment-related operations.

### 12.1 Pending Order

A pending order represents an order that has been created but has not yet completed its confirmation workflow.

### 12.2 Inventory Reservation During Checkout

The documented checkout flow reserves inventory before continuing with payment initialization.

The reservation uses a 10-minute TTL.

If checkout setup fails, the code attempts to release the reservation and cancel the pending order.

Cleanup failures are logged without hiding the original checkout error.

### 12.3 COD Flow

The documented COD checkout path:

1. Creates the order.
2. Reserves inventory.
3. Creates a COD payment record.
4. Starts a MongoDB transaction.
5. Commits the reservation.
6. Confirms the pending order.
7. Invokes the common fulfillment path.

The reservation commit and order confirmation are performed within the same transaction in the supplied implementation.

### 12.4 Online Payment Flow

The Razorpay checkout path:

1. Creates the order.
2. Reserves inventory.
3. Creates the Razorpay order.
4. Creates the local payment record.
5. Returns the payment information required by the frontend.
6. Waits for payment verification or webhook processing.

### 12.5 Common Fulfillment Path

The payment implementation uses a shared fulfillment function.

The documented responsibilities include:

- Confirming the pending order.
- Atomically claiming inventory publication.
- Publishing the inventory event only once.
- Clearing the customer's cart.
- Returning the final order.

The purpose of a shared fulfillment path is to avoid different business outcomes depending on whether payment confirmation arrives through frontend verification or a webhook.

### 12.6 Important Engineering Consideration

The order, payment, and inventory lifecycles are related but distinct.

An order being created does not mean it has been paid.

A payment being successful does not automatically mean every downstream operation has completed.

Each state transition must be handled carefully.

---

# PART 9: RAZORPAY PAYMENT INTEGRATION

## 13. Payment Integration

### Implementation Status: IMPLEMENTED PAYMENT WORKFLOW; CONTINUING RELIABILITY WORK

ReadyBuy's newer backend includes Razorpay integration.

The payment workflow includes:

- Creating Razorpay orders.
- Maintaining local payment records.
- Verifying payment signatures.
- Processing payment webhooks.
- Validating payment amount.
- Validating currency.
- Updating payment status.
- Finalizing order fulfillment.

### 13.1 Payment Creation

The backend creates a Razorpay order using the configured Razorpay client.

The local application also creates a payment record associated with the order and user.

The payment record contains information such as:

- Order reference.
- User reference.
- Amount.
- Currency.
- Payment method.
- Gateway.
- Payment status.
- Gateway order identifier.

### 13.2 Rupees and Paise

One important payment integration detail is that Razorpay expects monetary amounts in paise.

The local application stores the amount in rupees.

Conversion:

    amountInPaise = Math.round(amountInRupees * 100);

Example:

    ₹500 = 50000 paise

The backend must validate the payment amount received from the gateway against the expected local amount.

This prevents accepting an amount that does not match the application's payment record.

### 13.3 Payment Signature Verification

After payment, the backend verifies the payment signature.

The signature verification process checks that the payment information has been signed using the expected gateway secret.

The implementation uses cryptographic HMAC verification and timing-safe comparison.

A failed signature check must prevent payment confirmation.

### 13.4 Frontend Payment Verification

The frontend verification path:

1. Receives payment details from the gateway flow.
2. Sends the relevant payment information to the backend.
3. Backend locates the local payment record.
4. Backend checks that the payment belongs to the authenticated user.
5. Backend verifies the Razorpay order and payment information.
6. Backend validates the payment signature.
7. Backend finalizes the successful payment.
8. Backend invokes the common order fulfillment path.

The implementation also handles an already-paid payment without repeating the successful business operation.

### 13.5 Webhook Processing

Razorpay webhooks allow the gateway to notify the application about payment events.

The documented webhook workflow includes:

- Reading the Razorpay event ID.
- Reading the exact raw request body.
- Verifying the webhook signature.
- Parsing the verified payload.
- Processing the event.
- Returning an appropriate response.

Signature verification occurs before JSON parsing in the supplied implementation.

This is important because webhook signature validation must use the original request body.

### 13.6 Supported Payment Events

The documented payment service handles:

- payment.captured
- payment.failed
- order.paid

For successful payment events, the backend:

1. Identifies the local payment record.
2. Checks the expected payment amount.
3. Validates the currency.
4. Finalizes the payment.
5. Invokes the common fulfillment workflow.

For payment.failed, the implementation updates an eligible non-paid payment record with failure information.

### 13.7 Webhook Idempotency

Gateway webhooks may be delivered more than once.

The implementation uses the Razorpay event ID to recognize previously received webhook events.

The event record tracks whether processing has completed.

This prevents blindly processing every repeated webhook as a new business operation.

### 13.8 Concurrent Payment Confirmation

The implementation includes conditional payment-status updates.

If another request has already changed the payment to PAID, the service retrieves the current payment state instead of blindly repeating the transition.

The shared fulfillment path also protects inventory-event publication from being repeated through competing payment-confirmation paths.

### 13.9 Payment Testing

The documented payment testing work covers:

- Rupees-to-paise conversion.
- Payment signature validation.
- Webhook signature validation.
- Payment event handling.
- Payment and order finalization behavior.
- Outbox event creation.

Do not claim actual live-money transactions or successful production payment deployment unless separately verified.

### 13.10 Interview Explanation

"I integrated Razorpay into ReadyBuy. The backend creates a gateway order and maintains a corresponding local payment record. During verification, I validate the payment signature and check the amount and currency. I also implemented webhook processing with event-ID-based idempotency because gateway events may be delivered more than once. Both frontend verification and webhook confirmation use a common payment-finalization path."

---

# PART 10: TRANSACTIONAL OUTBOX

## 14. Transactional Outbox Pattern

### Implementation Status: IMPLEMENTED CORE OUTBOX FUNCTIONALITY; ADVANCED RELIABILITY IMPROVEMENTS PLANNED

The transactional outbox pattern addresses a consistency problem between database updates and asynchronous event publishing.

### 14.1 The Problem

Consider a successful order operation.

The application must:

1. Update the database.
2. Publish an event to RabbitMQ.

These are two separate operations.

A failure can occur between them.

Example:

Database update succeeds.

RabbitMQ publishing fails.

Result:

The database contains the updated business state, but downstream consumers never receive the event.

This is a dual-write problem.

### 14.2 Outbox Solution

The transactional outbox pattern stores the business update and the corresponding event in the database transaction.

The transaction writes:

- Business data.
- Outbox event.

Both are committed together.

A separate publisher reads unpublished events and sends them to RabbitMQ.

### 14.3 Architecture

Business Request
      |
      v
MongoDB Transaction
      |
      +---- Business Data Update
      |
      +---- Outbox Event Insert
      |
      v
Transaction Commit
      |
      v
Outbox Publisher
      |
      v
RabbitMQ
      |
      v
Consumer

### 14.4 Why This Helps

If the database transaction fails, neither the business update nor the corresponding outbox event should be committed.

If the transaction succeeds but publishing fails, the outbox event remains available for another publishing attempt.

This avoids relying on one uninterrupted database-plus-broker operation.

### 14.5 Publisher Responsibilities

The publisher is responsible for:

- Finding eligible unpublished events.
- Publishing them to RabbitMQ.
- Tracking publication state.
- Handling failures.
- Retrying eligible events.

### 14.6 Outbox Testing

The documented outbox test suite passed 25 tests.

The work established tested behavior for the outbox functionality.

The 25-test result must not be interpreted as proof that all future publisher-recovery or multi-publisher reliability requirements are complete.

### 14.7 Remaining Reliability Work

The roadmap includes:

- Publisher leases.
- Prevention of concurrent publishers claiming the same event.
- Better recovery after publishing failures.
- Concurrency and failure testing.

### 14.8 Interview Explanation

"I introduced the transactional outbox pattern to address the dual-write problem between database updates and RabbitMQ publishing. The business operation and its corresponding event are persisted together in a database transaction. A separate publisher then reads unpublished events and sends them to RabbitMQ. This makes event publishing recoverable when the message broker is temporarily unavailable."

---

# PART 11: IDEMPOTENCY AND CONCURRENCY

## 15. Idempotency

### Implementation Status: IMPLEMENTED IN INVENTORY AND PAYMENT-RELATED FLOWS

Idempotency ensures that repeating the same logical operation does not create additional unintended business effects.

It is particularly important in e-commerce because:

- Clients may retry requests.
- Webhooks may be delivered more than once.
- Message consumers may receive duplicates.
- Multiple backend operations may overlap.

### 15.1 Inventory Idempotency

The same order must not reserve the same stock repeatedly.

Repeated commit or release operations must not apply the same stock transition multiple times.

The inventory implementation includes these protections.

### 15.2 Payment Idempotency

The same payment event must not create repeated successful fulfillment operations.

ReadyBuy uses event identifiers for webhook deduplication and payment state checks.

### 15.3 Outbox Idempotency

Outbox events need stable identifiers.

Consumers should recognize previously processed events so duplicate deliveries do not repeat the same business operation.

The complete consumer-side deduplication lifecycle should only be claimed as implemented if verified in the current consumer code.

---

## 16. Concurrency Control

### Implementation Status: IMPLEMENTED IN INVENTORY CORE

Concurrency occurs when multiple operations attempt to access or update shared data at overlapping times.

### Example: Last Unit of Stock

Initial stock = 1.

Two customers attempt checkout.

Request A attempts reservation.

Request B attempts reservation.

Expected result:

- One request successfully reserves the unit.
- The other request receives an unavailable-stock result.

The inventory implementation includes competing-request testing for this scenario.

### 16.1 Why Simple Read-Then-Write Is Dangerous

A naive implementation might:

1. Read current stock.
2. Check whether stock is available.
3. Decrease stock.

Two concurrent requests can both read the same available stock before either update is completed.

This creates a race condition.

### 16.2 Atomic Database Operations

Conditional atomic updates help ensure that stock is changed only when the required conditions are satisfied.

Transactions can coordinate multiple related changes.

### 16.3 Concurrency Testing

Testing must verify the final inventory state, not simply whether each request returned a response.

For example, when two requests compete for the last unit, the final state must not represent two successful reservations.

---

# PART 12: ADVANCED RELIABILITY ROADMAP

## 17. Current Engineering Roadmap

The following roadmap reflects the newer ReadyBuy backend development plan.

Items in this section must not be presented as completed merely because they have been designed or discussed.

### Step 1: Inventory Expiration Worker

Status: PLANNED / REMAINING RELIABILITY WORK

Objective:

Make reservation expiration automatic and recoverable after application restarts.

Expected engineering concerns:

- Automatic execution.
- Finding expired reservations.
- Safe stock restoration.
- Idempotent expiration.
- Restart recovery.
- Avoiding duplicate processing.

### Step 2: Refund Reconciliation

Status: PLANNED

Objective:

Handle late payment outcomes and ensure that a payment received after its associated reservation or order has become invalid does not result in an incorrect fulfilled order.

The planned reconciliation mechanism must make the refund outcome durable.

Important concepts:

- Late payment events.
- Order-state validation.
- Payment reconciliation.
- Refund persistence.
- Duplicate event handling.

Do not claim a completed refund reconciliation worker or production refund integration.

### Step 3: RabbitMQ Connection and Channel Recovery

Status: PLANNED

Objective:

Strengthen RabbitMQ communication when connections or channels fail.

Engineering considerations:

- Connection interruption.
- Channel closure.
- Reconnection.
- Channel recreation.
- Publisher recovery.
- Avoiding event loss.

### Step 4: Outbox Publisher Lease

Status: PLANNED

Objective:

Prevent multiple publisher instances from simultaneously claiming and publishing the same outbox event.

A lease-based design can associate an event with a temporary publisher claim.

The publisher should be able to recover from abandoned claims.

This is a planned reliability improvement, not an assertion that distributed publisher leasing is complete.

### Step 5: Legacy Inventory Cleanup

Status: PLANNED

Objective:

Eliminate older conflicting stock-mutation paths.

The objective is to establish a consistent inventory lifecycle in which reservation-related operations are the authoritative mechanism for the newer order flow.

### Step 6: Concurrency and Failure Testing

Status: PLANNED / CONTINUING

Objective:

Verify the complete inventory and order lifecycle under realistic concurrency and failure conditions.

Potential scenarios:

- Competing reservations.
- Duplicate payment notifications.
- Application restart during processing.
- Message broker interruption.
- Publisher crash.
- Expired reservations.
- Late payment.
- Duplicate event processing.
- Failed order confirmation.
- Recovery after partial failure.

Only report tests that have actually been executed and passed.

---

# PART 13: TESTING AND VERIFICATION

## 18. Automated Testing

### Implementation Status: IMPLEMENTED TEST SUITES

The newer ReadyBuy backend uses Vitest for automated testing.

Testing focuses on business correctness, idempotency, concurrency, and failure scenarios.

### 18.1 Inventory Reservation Tests

Documented result:

12 tests passed.

Tested behavior includes:

- Per-size reservation.
- Unavailable inventory handling.
- Reservation rollback.
- Same-order idempotency.
- Oversell prevention.
- Reservation commit.
- Reservation release.
- Expiration-related restoration.
- Repeated lifecycle operation protection.

### 18.2 Outbox Tests

Documented result:

25 tests passed.

These tests cover the documented outbox functionality.

Do not assume they establish the completion of publisher leases, connection recovery, or every future distributed failure scenario.

### 18.3 Payment Tests

Payment testing covers:

- Rupees-to-paise conversion.
- Payment signature verification.
- Webhook signature verification.
- Payment event handling.
- Payment finalization.
- Outbox event integration.

No overall payment test count is established in this document.

### 18.4 Why These Tests Matter

A backend workflow can appear correct in a simple sequential demonstration but fail when:

- Requests arrive concurrently.
- An operation is retried.
- A process crashes.
- A message is delivered twice.
- An external service becomes unavailable.

Tests should verify the final persisted state and the correctness of repeated operations.

---

# PART 14: ENGINEERING CHALLENGES

## 19. Important Problems Addressed in ReadyBuy

### Challenge 1: Stale Cache Data

Problem:

A product is updated in MongoDB, but an older value may remain in Redis.

Solution:

Invalidate dependent cached entries when product information changes.

Concepts:

- Cache invalidation.
- Cache consistency.
- TTL.
- Cache-aside.

### Challenge 2: Inventory Overselling

Problem:

Multiple customers may attempt to purchase the last available unit.

Solution:

Use reservation operations with concurrency protection and idempotent lifecycle transitions.

Concepts:

- Atomic updates.
- Concurrency.
- Race conditions.
- Inventory reservation.

### Challenge 3: Abandoned Checkout

Problem:

A customer may start checkout but never complete payment.

Solution:

Reserve inventory temporarily and provide release/expiration mechanisms.

Concepts:

- Temporary reservation.
- TTL.
- Commit.
- Release.
- Expiration.

### Challenge 4: Duplicate Payment Webhooks

Problem:

A payment gateway may send the same event more than once.

Solution:

Track event identifiers and avoid repeating already-processed business operations.

Concepts:

- Event idempotency.
- Deduplication.
- Payment state transitions.

### Challenge 5: Database and Message Broker Consistency

Problem:

A database update may succeed while RabbitMQ publishing fails.

Solution:

Use the transactional outbox pattern to persist business changes and corresponding events together.

Concepts:

- Dual-write problem.
- Database transactions.
- Outbox publisher.
- Retry and recovery.

### Challenge 6: Multiple Payment Confirmation Paths

Problem:

The same payment can be confirmed through frontend verification and gateway webhooks.

Solution:

Use a common payment-finalization path and guard payment/order transitions against repeated processing.

Concepts:

- Idempotency.
- Shared business logic.
- Conditional state updates.
- Concurrency.

---

# PART 15: TECHNICAL INTERVIEW REFERENCE

## 20. Frequently Asked ReadyBuy Questions

### Q1. Explain ReadyBuy.

ReadyBuy is a full-stack MERN e-commerce platform built using React, Node.js, Express.js, and MongoDB. It includes customer shopping functionality, administrative management, JWT authentication, Redis caching, RabbitMQ messaging, and Docker-based containerization.

It has more than 30 REST APIs and 10+ administrative modules.

My newer ReadyBuy 2.0 development focuses on backend reliability, including inventory reservations, payment processing, idempotency, and transactional outbox functionality.

### Q2. Why did you choose MongoDB?

MongoDB provides a document-oriented data model suitable for the application's product, user, cart, and order information.

Mongoose helps organize database interaction through schemas and models.

### Q3. Why did you use Redis?

Redis reduces repeated database access by caching frequently requested data.

In ReadyBuy, it is used for product-, category-, and cart-related information.

Cache invalidation is important when underlying data changes.

### Q4. How does cache invalidation work?

When a product changes, its dependent cache entries must be invalidated.

Otherwise, a customer may receive outdated information even though the database contains the latest value.

### Q5. Why did you use RabbitMQ?

RabbitMQ allows asynchronous communication between application components.

A producer publishes a message, RabbitMQ routes it to a queue, and a consumer processes it independently.

### Q6. What is the inventory reservation problem?

When customers begin checkout, inventory should not necessarily be permanently consumed immediately.

A reservation temporarily allocates available stock to an order.

It can subsequently be committed, released, or expired.

### Q7. How did you prevent overselling?

I introduced per-size inventory tracking and reservation operations with concurrency protection.

The implementation includes testing for two competing requests attempting to reserve the final available unit.

### Q8. Why is reservation idempotency important?

The same order may trigger repeated operations because of retries or duplicate requests.

Without idempotency, the same order could reserve or release inventory more than once.

### Q9. What is the transactional outbox pattern?

It solves the dual-write problem between database updates and message publishing.

Business data and the corresponding outbox event are stored within the same database transaction.

A separate publisher sends the persisted event to RabbitMQ.

### Q10. Why are Razorpay webhooks necessary?

The frontend payment response is not the only source of payment confirmation.

Webhooks allow Razorpay to notify the backend about payment events independently.

The backend verifies webhook signatures and processes the events safely.

### Q11. Why do you verify payment amounts?

The application must ensure that the amount reported by the payment gateway matches the expected amount stored in its payment record.

Razorpay uses paise, so the local rupee amount must be converted correctly before comparison.

### Q12. What is webhook idempotency?

It ensures that processing the same gateway event more than once does not repeat the same business operation.

ReadyBuy uses gateway event identifiers to recognize previously received events.

### Q13. What happens if RabbitMQ becomes unavailable?

The outbox pattern provides a persisted event record that can be retried by a publisher.

However, complete automatic connection/channel recovery is part of the remaining reliability roadmap and should not be claimed as fully completed.

### Q14. What happens if a customer abandons checkout?

The inventory reservation has a limited validity period.

The reservation should eventually be released or expired so that inventory becomes available again.

The automatic expiration worker and restart recovery are part of the remaining engineering work.

### Q15. What would you improve in ReadyBuy?

I would strengthen the complete order and inventory lifecycle.

My planned improvements include:

- Automatic reservation expiration and restart recovery.
- Durable refund reconciliation.
- RabbitMQ connection and channel recovery.
- Outbox publisher leases.
- Legacy inventory cleanup.
- More concurrency and failure testing.

These improvements focus on making the backend more reliable when requests are repeated, services fail, or operations execute concurrently.

---

# PART 16: IMPLEMENTATION STATUS SUMMARY

## 21. Verified Project Knowledge

The following table separates the original application, newer implementation, and remaining roadmap.

| Feature | Status |
|---|---|
| MERN e-commerce application | Implemented |
| 30+ REST APIs | Documented |
| JWT authentication | Implemented |
| Role-based access control | Implemented |
| 10+ administrative modules | Documented |
| Product catalog supporting 200+ products | Documented |
| Redis caching | Implemented |
| Cache invalidation | Implemented |
| RabbitMQ integration | Implemented |
| Docker containerization | Implemented |
| Cloudinary integration | Implemented |
| Per-size inventory model | Implemented |
| Inventory reservation lifecycle | Implemented and tested |
| Inventory idempotency | Implemented and tested |
| Competing last-unit protection | Tested |
| 12 inventory tests | Passed |
| Razorpay payment workflow | Implemented |
| Payment signature verification | Implemented |
| Webhook signature verification | Implemented |
| Payment event deduplication | Implemented |
| Common payment fulfillment path | Implemented |
| Transactional outbox core | Implemented |
| 25 outbox tests | Passed |
| Automatic expiration worker recovery | Remaining roadmap |
| Durable refund reconciliation | Planned |
| RabbitMQ connection/channel recovery | Planned |
| Outbox publisher lease | Planned |
| Legacy inventory cleanup | Planned |
| Full lifecycle failure testing | Continuing |

The statuses describe the documented development state. They do not establish a live production deployment or independent audit of the current repository.

---

## 22. Important Engineering Distinctions

AskAnurag must understand these differences when answering questions.

### Inventory Reservation vs Inventory Deduction

Reservation temporarily allocates available inventory.

Commit finalizes that allocation.

Release or expiration returns reserved inventory to availability.

These operations must not be treated as interchangeable.

### Order Creation vs Order Confirmation

Creating a pending order does not necessarily mean the order is confirmed.

Confirmation happens after the appropriate checkout and payment conditions are satisfied.

### Payment Success vs Order Fulfillment

A successful payment is a payment-state transition.

Order fulfillment is a separate application workflow.

The system must coordinate them without accidentally repeating business effects.

### Event Publishing vs Event Processing

Publishing an event means sending it to the message broker.

Processing an event means a consumer performs the corresponding business operation.

Successful publishing does not automatically prove successful downstream processing.

### Idempotency vs Exactly-Once Delivery

Idempotency protects business operations against repeated execution.

It does not guarantee that a message broker will deliver every message exactly once.

### Transactional Outbox vs Distributed Transaction

The transactional outbox persists the business update and corresponding event in one local database transaction.

It does not create a single atomic transaction across MongoDB and RabbitMQ.

---

# PART 17: ANURAGAI RESPONSE GUIDELINES

## 23. How to Answer ReadyBuy Questions

ReadyBuy is Anurag's strongest backend engineering project.

When answering related questions, AskAnurag should prioritize:

1. The actual implementation.
2. The engineering problem being solved.
3. The design decision.
4. How the workflow operates.
5. Important failure scenarios.
6. Verified testing evidence.
7. Remaining limitations.

### Rules

1. Describe ReadyBuy as a MERN e-commerce application.
2. Preserve the original project features.
3. Mention Redis and RabbitMQ as documented technologies.
4. Explain the Repository-Service-Controller architecture accurately.
5. Distinguish ReadyBuy's original functionality from newer ReadyBuy 2.0 work.
6. Do not claim every planned reliability feature is complete.
7. Do not invent database schema fields beyond documented information.
8. Do not invent performance benchmarks.
9. Do not claim 200+ active customers; the documented figure concerns the product catalog.
10. Do not claim 10K+ concurrent users.
11. Do not invent production traffic or uptime measurements.
12. Do not claim actual live payment transactions without evidence.
13. Do not claim all RabbitMQ recovery mechanisms are complete.
14. Do not claim durable refund reconciliation is complete.
15. Mention the 12 inventory tests and 25 outbox tests only in their correct contexts.
16. When asked about a specific implementation detail that is unavailable, acknowledge the missing information.

---

## 24. Related Knowledge Documents

For more information, retrieve:

### Technical Knowledge

- `skills/skills.md`
- `profile/skills.md`

### Personal and Career Profile

- `profile/about.md`
- `profile/education.md`

### Other Projects

- `projects/medicare.md`
- `projects/studywithme.md`

### Interview Preparation

- `interview/backend.md`
- `interview/projects.md`
- `interview/behavioural.md`

### AskAnurag Architecture

- `profile/genai.md`

These documents should complement one another.

This file is the primary source for ReadyBuy-specific implementation questions.
