# AI-200 Cloud Backend Labs Mastery Tracker

Last verified against Microsoft Learn: 2026-05-30

Certification: Microsoft Certified: Azure AI Cloud Developer Associate (beta)

Exam: AI-200 - Developing AI Cloud Solutions on Azure

This tracker is for mastering AI-200 before moving to AI-103. It is deliberately more detailed than a simple exam checklist. The official exam objectives are preserved in the domain checklist, and the learning sequence is reordered so each implementation builds on concepts learned earlier.

## Current Status Dashboard

Last status update: 2026-07-27

| Status | Meaning |
| --- | --- |
| `[DONE]` | Completed, explained, and verified enough for current sprint level. |
| `[ACTIVE]` | Currently being learned or implemented. |
| `[NEXT]` | Coming in the next one or two sessions. |
| `[TODO]` | Pending for later in the roadmap. |
| `[BLOCKED]` | Waiting for user decision, Azure consent, missing access, or external setup. |

### Where We Are Sitting Now

| Area | Status | Current position |
| --- | --- | --- |
| Sprint plan | `[ACTIVE]` | Recovery schedule at approximately 3 hours/day; the original 8-week date is no longer realistic after the July study gaps. |
| Project style | `[ACTIVE]` | Building a functional AI cloud backend, not only theory. |
| Current project slice | `[ACTIVE]` | Cosmos DB SDK CRUD, partition-key queries, RU inspection, pagination, and a real Azure Functions Change Feed trigger are working. |
| Current concept | `[ACTIVE]` | Cosmos DB vector embedding policy, vector indexing policy, and filtered similarity search. |
| Next implementation | `[ACTIVE]` | Add a three-dimensional cosine vector policy and `flat` index to the existing lab container, then query with `VectorDistance`. |
| Next Azure topic | `[NEXT]` | Close Cosmos DB vector search and begin Azure Database for PostgreSQL with `pgvector`. |
| Azure resources | `[ACTIVE]` | User-created Service Bus, Key Vault, Free App Configuration, and Free Tier Cosmos DB resources exist. No further Azure resources will be created, changed, or deleted without explicit consent. |
| Exam target | `[ACTIVE]` | Revised implementation-complete target is 2026-09-06; realistic exam-readiness window is 2026-09-14 through 2026-09-21, subject to the final readiness gate. |

### Current Azure Lab Inventory

| Resource | Status | Notes |
| --- | --- | --- |
| Resource group `AI200-Labs-RG` | `[ACTIVE]` | Dedicated AI-200 lab resource group. Cleanup plan is to delete the group when the AI-200 Azure labs are no longer needed. |
| Service Bus namespace `ai200-labs-sb-joshi-202606` | `[ACTIVE]` | Standard tier in `centralindia`; needed because topics/subscriptions come soon. Cost is prorated while the namespace exists. |
| Queue `learning-requests-queue` | `[ACTIVE]` | `lockDuration=PT30S`, `maxDeliveryCount=5`, `deadLetteringOnMessageExpiration=true`, `defaultMessageTimeToLive=P14D`. |
| Topic `learning-events-topic` | `[ACTIVE]` | Standard-tier topic created for fan-out learning events. |
| Subscription `content-indexing-subscription` | `[DONE]` | Filtered with `event_type = 'ContentSubmitted'`. |
| Subscription `learning-recommendation-subscription` | `[DONE]` | Filtered with `event_type = 'LearningRequested'`. |
| Subscription `audit-log-subscription` | `[DONE]` | Keeps `$Default` / `1=1` catch-all filter for audit messages. |
| Active queue message | `[DONE]` | Active message count verified as `0` after happy-path completion and deferred-message completion. |
| Dead-letter messages | `[ACTIVE]` | Two DLQ messages exist from controlled failure tests: automatic `MaxDeliveryCountExceeded` and manual `Unsupported schema version`. |
| Local Function triggers | `[DONE]` | `HealthCheck` HTTP trigger, `DailyStudyReminder` timer trigger, and `ProcessLearningRequest` Service Bus trigger all loaded locally. |
| Key Vault `ai200kvjoshi202606` | `[ACTIVE]` | Azure RBAC enabled; the learner has `Key Vault Secrets Officer` at vault scope for the lab. |
| Secret `ai200-test-secret` | `[DONE]` | Two versions created; Python retrieved the current version and a pinned older version without logging the secret value. |
| App Configuration `ai200-appconfig-free-joshi-202607` | `[DONE]` | Free tier in `centralindia`; all five settings, labels, feature flag, sentinel, and Key Vault reference were migrated and verified. The accidentally created Standard store was deleted on 2026-07-14 to stop its daily charge. |
| Cosmos DB `ai200-cosmos-joshi-202607` | `[ACTIVE]` | Free Tier in `centralindia`; database `ai200-learning-db` has `learning-requests` and `leases` at 400 RU/s each. CRUD, RU inspection, pagination, Change Feed, and the Cosmos DB trigger are verified; vector search is active. |

### Current Open Gaps

- [x] [DONE] Added `python-dotenv` to `pyproject.toml` because the Service Bus sender uses `load_dotenv()`.
- [x] [DONE] Complete the real Service Bus message by receiver code, not from the portal.
- [x] [DONE] Record the final sender/receiver command sequence after the first end-to-end queue pass succeeds.
- [ ] [NEXT] Inspect or clean DLQ messages after recording the DLQ lesson.
- [ ] [NEXT] Decide whether to keep the manually cached Functions extension bundle note in setup docs.
- [ ] [TODO] Change the timer schedule from every 6 seconds to a realistic schedule before treating the Function project as clean.
- [x] [DONE] Publish a topic message and verify message count increases in all three subscriptions.
- [ ] [TODO] Keep the Standard Service Bus namespace for now; delete the namespace or `AI200-Labs-RG` later when Service Bus revision is no longer needed to stop the base charge.

### Phase Snapshot

| Phase | Status | Notes |
| ---: | --- | --- |
| 0A | `[ACTIVE]` | Python/FastAPI foundation mostly complete; a few cleanup concepts remain. |
| 0B | `[ACTIVE]` | SDK lifecycle, retries, bindings vs SDK, and REST vs messaging are done; remaining foundation topics continue through project work. |
| 0C | `[ACTIVE]` | Azure identity basics done; service-principal environment auth and connection-string cases still need review. |
| 1 | `[ACTIVE]` | Local HTTP, Timer, and Service Bus trigger labs are complete; deployment/configuration cleanup remains later. |
| 2 | `[ACTIVE]` | Service Bus labs are complete at sprint level; Event Grid concepts are complete locally, with real Azure Event Grid resource creation still optional/pending consent. |
| 3 | `[DONE]` | Key Vault retrieval/versioning and App Configuration labels, feature flags, Key Vault references, refresh, sentinel, runtime integration, and failure diagnosis are complete at sprint level. |
| 4 | `[ACTIVE]` | Cosmos DB core SDK, RU, queries, pagination, and Change Feed are complete; vector policy and similarity-search implementation remain active. |
| 5-10 | `[TODO]` | PostgreSQL, Redis, containers, orchestration, observability, and troubleshooting come later in the sprint. |
| 11 | `[TODO]` | Final exam readiness review. |

## Project Decision

The primary AI-200 workspace is the focused Python project in `AI200.CloudBackendLabs`.

SmartCertify remains:

- The AZ-204 reference application.
- A source of optional revision exercises for concepts already implemented there.
- A possible later capstone for applying selected AI-200 features after the focused labs are understood.

We will not add every AI-200 experiment to SmartCertify. A smaller project keeps each lab understandable and avoids spending study time debugging unrelated microservices.

## Study Commitment And Estimate

Available sprint study time: approximately 3 hours per day, or 21 hours per week.

| Target | Estimated time |
| --- | ---: |
| Targeted AZ-204 bridge revision inside the early AI-200 phases | 2 weeks |
| Beginner Python foundation while building the starter API | 2 weeks |
| AI-200 exam readiness with labs and revision at 1.5 hours/day | 16-18 weeks |
| AI-200 exam readiness sprint at 3 hours/day | 8 weeks |
| Comfortable AI-200 mastery with troubleshooting drills | 10-12 weeks at 3 hours/day |
| AI-103 mastery after AI-200 | 14-18 weeks |

The AZ-204 revision is not a separate restart. Existing AZ-204 knowledge is revised while we build the clean AI-200 lab project.

If studying at 1.5 hours/day, the older recommended AI-200 exam-booking window was 2026-10-12 through 2026-11-01. With a consistent 3 hours/day and the second recovery plan adopted on 2026-07-27, implementation should finish in early September and exam readiness should be evaluated in mid-September. Booking still waits until the final readiness gate is complete and the live Microsoft study guide has been checked again.

### Accelerated AI-200 Exam Sprint

As of 2026-06-13, the active goal is to prepare for AI-200 in approximately 8 weeks while still building a functional project. The daily commitment is approximately 3 hours. This is an exam-readiness sprint with broad objective coverage, followed by optional mastery depth where needed.

| Sprint target | Date |
| --- | ---: |
| Sprint start | 2026-06-13 |
| Original target ready window | 2026-08-08 through 2026-08-13 |
| Revised implementation-complete target | 2026-09-06 |
| Revised exam-readiness window | 2026-09-14 through 2026-09-21 |
| Possible exam window | 2026-09-16 through 2026-09-25, only after passing the readiness gate |

To make the 8-week target realistic:

1. Daily study should increase from 90 minutes to approximately 3 hours when possible.
2. Each topic should produce a working project feature, focused lab, or troubleshooting note.
3. Avoid optional rabbit holes unless they map directly to an AI-200 objective.
4. Use the project as the center of learning: API, Functions, messaging, data, containers, security, and observability.
5. Keep AI-103 as the next path after AI-200: Microsoft Foundry, agents, RAG, multimodal apps, evaluations, and responsible AI.

### Recovery And Revision Plan - 2026-07-18

The learner returned after three full missed study days and reported that earlier material no longer felt fresh. Revision is now built into every session rather than postponed until the end.

| Time | Activity |
| ---: | --- |
| 30 minutes | Spaced recall from earlier phases without reading notes first. |
| 105 minutes | Continue the current implementation target. |
| 30 minutes | Run exam scenarios and one troubleshooting drill. |
| 15 minutes | Correct answers, update notes, and set the next target. |

Every seventh study session is a cumulative revision session covering Python/FastAPI, identity, Functions, Service Bus/Event Grid, Key Vault/App Configuration, and completed data services. Final exam booking requires at least two timed mock results of 80% or higher plus confident explanation of every official objective.

### Second Recovery Adjustment - 2026-07-27

- The last study interaction was 2026-07-19.
- Seven complete study days were missed from 2026-07-20 through 2026-07-26 because of office work.
- The learner is approximately one week behind the 2026-07-18 recovery schedule.
- Cosmos DB vector policy configuration and the real similarity query remain the immediate unfinished implementation.
- At approximately 3 hours/day for six days each week, implementation is now targeted for 2026-09-06 and exam readiness for 2026-09-14 through 2026-09-21.
- If study time falls below this pace, the exam window should move into late September or early October rather than dropping objectives.

## Daily Study System

Use [AI-200_DAILY_NOTES.md](AI-200_DAILY_NOTES.md) as the study journal. Each study session should record:

1. The session target, either a 90-minute normal session or a 3-hour sprint session.
2. Concepts taught and useful .NET comparisons.
3. Questions asked and answers given.
4. Commands or code written by the learner.
5. Results, errors, and troubleshooting lessons.
6. Tracker items completed.
7. The next session target.

Suggested 90-minute session:

| Time | Activity |
| ---: | --- |
| 10 minutes | Review the previous notes and answer recall questions. |
| 25 minutes | Learn one focused concept with a .NET comparison. |
| 40 minutes | Perform the hands-on exercise. |
| 10 minutes | Diagnose one issue or answer scenario questions. |
| 5 minutes | Update the notes and tracker. |

Accelerated sprint session when 3 hours are available:

| Time | Activity |
| ---: | --- |
| 20 minutes | Recall from previous session and fix small gaps. |
| 40 minutes | Learn the concept and exam decision rule. |
| 90 minutes | Implement the feature or focused lab. |
| 35 minutes | Test, break, troubleshoot, and answer scenario questions. |
| 15 minutes | Update notes, tracker, and next target. |

### Original Day 1 Target - Completed

- [x] [DONE] Understand how a Python project maps to familiar .NET concepts.
- [x] [DONE] Confirm the Python launcher with `py --version`.
- [x] [DONE] Learn what `pyproject.toml`, `src`, `__init__.py`, and `main.py` do.
- [x] [DONE] Create and activate a local virtual environment with guidance.
- [x] [DONE] Record questions and results in the daily notes.

## Official References

- [AI-200 certification page](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-cloud-developer-associate/)
- [AI-200 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-200)
- [AI-200T00-A official course](https://learn.microsoft.com/en-us/training/courses/ai-200t00)
- [AI-103 study guide for the later learning track](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)

The AI-200 study guide was last updated by Microsoft on 2026-05-05. Microsoft notes that the detailed bullets illustrate how a skill is assessed and that related topics may also appear in the exam. Therefore, we will cover the exact bullets and their supporting concepts.

## Exam Domains

| Official domain | Weight |
| --- | ---: |
| Develop containerized solutions on Azure | 20-25% |
| Develop AI solutions by using Azure data management services | 25-30% |
| Connect to and consume Azure services | 20-25% |
| Secure, monitor, troubleshoot Azure solutions | 20-25% |

## Completion Rules

Do not mark a concept complete merely because a resource was created in the Azure portal.

An item is complete only when we can:

1. Explain when to use the feature and when not to use it.
2. Implement a focused example in `AI200.CloudBackendLabs`, with an optional SmartCertify comparison where useful.
3. Run a positive test and at least one failure or troubleshooting test.
4. Record the important portal, CLI, SDK, configuration, cost, and exam notes.
5. Answer scenario questions that compare it with nearby Azure options.

Status convention:

- `[x] [DONE]` Completed, explained, and verified enough for current sprint level.
- `[ ] [ACTIVE]` Currently being learned or implemented.
- `[ ] [NEXT]` Coming in the next one or two sessions.
- `[ ] [TODO]` Pending for later.
- `[ ] [BLOCKED]` Waiting for user decision, Azure consent, missing access, or external setup.
- Existing code or Azure resources are a head start, not automatic completion.

## Existing SmartCertify Revision Reference

The repository already contains useful AZ-204 work. We will use it selectively for revision while learning AI-200, but it is not the primary AI-200 implementation project.

| Area | Existing starting point | AI-200 work still required |
| --- | --- | --- |
| Azure Functions | `SmartCertify.Functions` includes HTTP, timer, Service Bus, Cosmos DB change-feed, and Durable Functions examples. | Revisit triggers, bindings, deployment, configuration, retries, and an end-to-end AI-backend workflow. |
| Cosmos DB | Exam results are persisted to Cosmos DB and a change-feed function exists. | Revisit SDK queries, RU optimization, indexing, consistency, embeddings, vector policies, vector search, and semantic retrieval. |
| Service Bus | Queues and consumer examples exist. | Master messages, queues, topics, subscriptions, retries, competing consumers, and dead-letter handling. |
| Key Vault | Key Vault and managed identity integration exist in parts of the app. | Master retrieval, rotation, least privilege, caching considerations, failure diagnosis, and App Configuration integration. |
| Containers | ACR and an early Container Apps resource exist. | Learn Functions and backend concepts first. Later build images, use ACR Tasks, deploy to App Service, Container Apps, and AKS. |
| App Insights | Telemetry packages and role-name support exist. | Add OpenTelemetry instrumentation, distributed tracing, KQL, dashboards, workbooks, alerts, and troubleshooting drills. |

## Recommended Learning Sequence

This order intentionally differs from the order on the exam guide. Azure Functions and backend integration come before container-image and orchestration work so that we first understand the workloads we will later package and deploy.

| Phase | Topic | Why it comes here |
| ---: | --- | --- |
| 0A | Python onboarding | Learn enough Python to understand and write each lab rather than copy commands blindly. |
| 0B | Foundation review | Establish SDK, REST, Docker, distributed-system, and vector-search vocabulary. |
| 0C | Azure SDK and identity foundation | Learn `azure-identity`, `DefaultAzureCredential`, credential chains, and token-based authentication before service-specific labs. |
| 1 | Azure Functions | Start with small serverless APIs, triggers, bindings, local execution, configuration, and deployment. |
| 2 | Service Bus and Event Grid | Connect Functions and services into asynchronous workflows before adding infrastructure complexity. |
| 3 | Key Vault and App Configuration | Secure the runtime configuration before deploying more services. |
| 4 | Cosmos DB for NoSQL | Extend the existing exam-result work into AI-ready vector retrieval and change-feed processing. |
| 5 | PostgreSQL with pgvector | Learn schema design, indexing, resource sizing, RAG retrieval, metadata filters, and connection optimization. |
| 6 | Azure Managed Redis | Add caching, expiration, invalidation, streaming concepts, and fast vector similarity search. |
| 7 | ACR and App Service containers | Build, store, version, and deploy container images only after the backend is understood. |
| 8 | Azure Container Apps and KEDA | Add revision management and event-driven scaling. |
| 9 | AKS | Learn manifest-based deployment and operational troubleshooting. |
| 10 | OpenTelemetry and KQL | Instrument the full workflow, analyze logs and metrics, and practice fault diagnosis. |
| 11 | Final mastery review | Recheck every official bullet, complete scenario drills, and close gaps before exam booking. |

## Weekly Roadmap

| Weeks | Focus |
| --- | --- |
| 1-2 | Beginner Python, virtual environments, packages, FastAPI basics, tests, REST, practical pytest, HTTP-client async practice, and API-model validation. |
| 3 | Backend foundations: REST/status codes, JSON, retries/timeouts, idempotency, Docker basics, embeddings/vector-search basics. |
| 4 | Azure SDK and identity bridge: `azure-identity`, `DefaultAzureCredential`, credential chains, local sign-in, service principal environment auth, managed identity concepts. |
| 5-6 | Azure Functions, triggers/bindings, binding-versus-SDK decisions, HTTP and Service Bus function patterns. |
| 7 | Service Bus and Event Grid runtime behavior: settlement, DLQ, retries, filters, custom events. |
| 8 | Key Vault and App Configuration, including Python retrieval, Key Vault references, and feature-management lab. |
| 9-10 | Cosmos DB SDK usage, RU tuning, consistency, indexing, vector policies/indexes, vector search, and change feed. |
| 11-12 | PostgreSQL with `pgvector`, compute sizing, IOPS/memory/storage, PgBouncer, IVFFlat/HNSW, operator choice, RAG filters. |
| 13 | Azure Managed Redis caching, expiration, invalidation, streams/pub-sub, RediSearch, KNN/vector search, semantic cache, hybrid filters. |
| 14 | Docker, ACR, ACR Tasks, App Service containers, environment variables/secrets, managed-identity-friendly deployment patterns. |
| 15 | Container Apps, revisions, traffic management, Service Bus-driven KEDA scaling, logs/events/connectivity troubleshooting. |
| 16 | AKS manifests, startup/readiness/liveness probes, rollout health, logs/events/connectivity troubleshooting. |
| 17 | Observability: real OpenTelemetry trace across API, queue, function, data store, plus KQL queries in Log Analytics. |
| 18-20 | Buffer for mastery drills, gaps, live study-guide changes, and exam booking readiness. |

## Accelerated 8-Week Sprint Roadmap

| Week | Sprint focus |
| ---: | --- |
| 1 | Finish foundation and build the Learning Request API with models, validation, REST decisions, identity, SDK-client lifecycle, retries, bindings, and messaging concepts. |
| 2 | Azure Functions, Service Bus, Event Grid, trigger/binding patterns, queue/topic workflows, DLQ, and event retry behavior. |
| 3 | Key Vault, App Configuration, managed identity, secret retrieval, config labels, feature flag, and failure diagnosis. |
| 4 | Cosmos DB SDK, partition keys, point reads, queries, RU/indexing, vector search concepts, and change feed. |
| 5 | PostgreSQL with `pgvector` and Azure Managed Redis: embeddings, vector retrieval, metadata filters, cache, expiration, invalidation, and semantic cache. |
| 6 | Containers: Docker, ACR, ACR Tasks, App Service containers, Container Apps, KEDA, and AKS manifest basics. |
| 7 | Observability and troubleshooting: OpenTelemetry, distributed trace, Application Insights/Log Analytics, KQL, logs, metrics, and failure drills. |
| 8 | Exam revision: official guide crosscheck, scenario drills, weak-area fixes, exam sandbox, and final readiness checklist. |

## Phase 0A - Beginner Python Onboarding

Python is a required AI-200 skill. Because this is the first Python application in this learning journey, complete these topics by writing and running small examples with guidance.

### Python Project Setup

- [x] [DONE] Explain the difference between the `py` launcher and the `python` command on Windows.
- [x] [DONE] Create and activate a `.venv` virtual environment.
- [x] [DONE] Explain why each Python project should use an isolated virtual environment.
- [x] [DONE] Explain the role of `pyproject.toml` and compare it with a `.csproj` file.
- [x] [DONE] Install project packages only after reviewing the command and package purpose.
- [ ] [ACTIVE] Explain the `src` layout, packages, modules, `__init__.py`, and editable installs.
- [x] [DONE] Run a Python file and use the interactive Python prompt.

### Python Language Basics

- [x] [DONE] Write variables using strings, integers, floats, booleans, and `None`.
- [x] [DONE] Explain indentation and compare it with C# braces.
- [x] [DONE] Use type hints and explain how they differ from C# compile-time type enforcement.
- [x] [DONE] Use lists and dictionaries for simple lab data.
- [ ] [TODO] Explain tuples and sets.
- [x] [DONE] Write `if`, `elif`, and `else` conditions.
- [x] [DONE] Write `for` loops.
- [ ] [TODO] Write `while` loops.
- [x] [DONE] Define and call functions with parameters and return values.
- [x] [DONE] Use classes, constructors, and simple data models.
- [x] [DONE] Create a simple Pydantic model for API-style data.
- [x] [DONE] Trigger and handle a Pydantic validation error.
- [x] [DONE] Import code from another module.

### Practical Python For Azure Labs

- [x] [DONE] Read and write JSON with `json.dumps(...)` and `json.loads(...)`.
- [x] [DONE] Read environment variables.
- [x] [DONE] Handle exceptions with `try`, `except`, and `finally`.
- [x] [DONE] Add useful logs.
- [ ] [TODO] Explain `async` and `await` with a C# comparison.
- [ ] [TODO] Practice real async with an HTTP client.
- [ ] [ACTIVE] Use package documentation to call a Python SDK method.
- [ ] [ACTIVE] Explain dependency installation, editable installs, and version constraints.
- [x] [DONE] Run one mini-lab that introduces `DefaultAzureCredential`.

### FastAPI And Tests

- [x] [DONE] Explain how FastAPI maps to ASP.NET Core minimal APIs.
- [x] [DONE] Set up and run the starter FastAPI application.
- [x] [DONE] Read and explain the `/health` endpoint.
- [x] [DONE] Add one small API endpoint with guidance.
- [x] [DONE] Explain request models, response models, status codes, and automatic API documentation.
- [x] [DONE] Run the initial `pytest` health-endpoint test.
- [x] [DONE] Explain how `pytest` compares with xUnit.
- [x] [DONE] Debug small Python errors and record the lessons: indentation, undefined `app`, import paths, validation errors, and editable install behavior.

## Phase 0B - Foundation Review

Microsoft expects proficiency in Azure SDKs, third-party SDKs, Azure data services, monitoring, messaging, eventing, vector databases, Python, and containerized apps.

### Developer Foundation

- [ ] [ACTIVE] Explain REST resources, HTTP methods, status codes, headers, JSON serialization, pagination, idempotency, retries, and timeouts.
- [ ] [NEXT] Confirm the Phase 0A Python onboarding exercises are complete.
- [ ] [NEXT] Use an Azure SDK client from Python and from the existing .NET application.
- [ ] [ACTIVE] Explain SDK authentication with credentials, connection strings, and managed identity.
- [x] [DONE] Explain Azure SDK client lifecycle and why clients should usually be reused.
- [x] [DONE] Explain Azure SDK retry configuration at a high level.
- [x] [DONE] Explain when Azure Functions bindings are enough and when explicit Azure SDK clients are better.
- [x] [DONE] Explain synchronous request-response calls versus asynchronous messaging and eventing.
- [ ] [ACTIVE] Explain transient faults, retry policies, backoff, poison messages, and idempotent handlers.

### AI Data Foundation

- [ ] [TODO] Explain embeddings, vector dimensions, distance metrics, similarity search, semantic retrieval, metadata filters, and RAG.
- [ ] [TODO] Explain vector indexing tradeoffs: faster retrieval, memory or compute cost, recall, latency, and ingestion overhead.
- [ ] [TODO] Compare a system of record, a cache, a message broker, an event router, and a vector store.

### Container Foundation

- [ ] [TODO] Explain images, containers, registries, tags, digests, layers, Dockerfiles, build context, ports, and environment variables.
- [ ] [TODO] Explain health checks, logs, revisions, replicas, autoscaling, orchestration, and manifests.
- [ ] [TODO] Build and run one small local Docker image before creating Azure images.

## Phase 0C - Azure SDK And Identity Foundation

This bridge phase prevents friction in almost every later Azure lab. The principle is: prefer token-based authentication over connection strings when possible.

### Azure Identity Concepts

- [x] [DONE] Explain `azure-identity`.
- [x] [DONE] Explain `DefaultAzureCredential`.
- [x] [DONE] Explain the credential chain used by `DefaultAzureCredential`.
- [x] [DONE] Compare local development sign-in with deployed managed identity.
- [ ] [NEXT] Explain service principal authentication through environment variables.
- [x] [DONE] Explain managed identity at a high level.
- [x] [DONE] Explain token-based authentication versus connection strings.
- [x] [DONE] Identify cases where connection strings are still common or useful for local learning.

### Mini-Lab

- [x] [DONE] Install only the minimal Azure SDK package needed for the identity lab after reviewing it.
- [x] [DONE] Create a small local script that constructs `DefaultAzureCredential`.
- [x] [DONE] Record what happens locally when `DefaultAzureCredential` is constructed versus when a token is requested.
- [ ] [NEXT] Document how the same code would authenticate in Azure with managed identity.

## Phase 1 - Azure Functions First

Official objective: develop and implement Azure Functions.

### Concepts

- [ ] [NEXT] Explain Function Apps, functions, hosting plans, serverless execution, scaling, cold starts, and stateless design.
- [x] [DONE] Build a serverless HTTP API.
- [ ] [ACTIVE] Implement and compare HTTP, timer, Service Bus, Event Grid, and Cosmos DB triggers. HTTP, Timer, and Service Bus trigger happy paths are complete.
- [ ] [TODO] Implement input and output bindings.
- [ ] [TODO] Implement at least one trigger-and-binding combination.
- [ ] [TODO] Explain binding-versus-SDK decision criteria.
- [x] [DONE] Explain trigger metadata and binding expressions for HTTP, Timer, and Service Bus trigger basics.
- [ ] [TODO] Use dependency injection, logging, and environment-based configuration in a Function App.
- [x] [DONE] Run and debug Functions locally.
- [ ] [TODO] Configure and deploy a Function App.
- [ ] [TODO] Configure Function App settings and understand where secrets belong.
- [x] [DONE] Diagnose local Function startup issues: missing Service Bus binding extension and malformed connection string setting.
- [ ] [TODO] Explain when Durable Functions are useful as a supporting concept, while keeping the assessed AI-200 Functions scope clear.

### AI200.CloudBackendLabs Lab

- [ ] [ACTIVE] Create HTTP, timer, Service Bus, and Cosmos change-feed Function examples with guidance. HTTP, Timer, and Service Bus are complete; Cosmos change-feed remains later.
- [x] [DONE] Create a small lab that uses both HTTP and Service Bus patterns.
- [ ] [TODO] Choose one active study-content workflow and document its trigger, bindings, settings, retries, logs, and expected output.
- [ ] [TODO] Deploy or revalidate a Function App only after explicit consent, then record the verification steps.
- [ ] [TODO] Optionally compare the focused lab with the existing SmartCertify Functions examples for AZ-204 revision.

## Phase 2 - Backend Messaging And Eventing

Official objective: develop event- and message-based AI solutions.

### Azure Service Bus

- [x] [DONE] Explain namespaces, messages, queues, topics, subscriptions, senders, receivers, and processors.
- [x] [DONE] Compare queues with topics and subscriptions.
- [x] [DONE] Queue and process backend operations end to end with real Azure Service Bus.
- [x] [DONE] Implement a queue producer and consumer.
- [x] [DONE] Implement a topic with multiple subscriptions and verify fan-out behavior.
- [ ] [TODO] Explain competing consumers.
- [x] [DONE] Configure and verify topic subscription filters.
- [x] [DONE] Compare peek-lock with receive-and-delete mode.
- [x] [DONE] Explain message settlement: complete, abandon, defer, and dead-letter.
- [x] [DONE] Handle dead-letter queue messages through a controlled manual dead-letter.
- [x] [DONE] Inspect and reason about DLQ messages in the Azure Portal.
- [ ] [TODO] Explain DLQ resubmission/reprocessing strategy.
- [x] [DONE] Explain delivery count, lock duration, duplicate processing, retries, and idempotency.
- [x] [DONE] Diagnose a message that repeatedly fails processing and moves to DLQ after `MaxDeliveryCountExceeded`.

### Azure Event Grid

- [x] [DONE] Explain event-driven workflows, event sources, topics, subscriptions, handlers, and event schemas.
- [x] [DONE] Compare Event Grid with Service Bus.
- [ ] [ACTIVE] Publish and consume a custom event. Local Event Grid-style payload and handler are complete; real Azure Event Grid publish is pending explicit consent.
- [x] [DONE] Explain and simulate event filtering by `eventType` and `subject`.
- [x] [DONE] Explain retries and dead-letter destinations.
- [x] [DONE] Explain Event Grid delivery behavior when retries fail.
- [x] [DONE] Explain Event Grid dead-lettering behavior: failed events can be written to a configured Storage Account blob container after retry exhaustion.
- [ ] [TODO] Explain the CloudEvents schema as a supporting concept.
- [ ] [TODO] Diagnose an event subscription that does not invoke its handler.

### AI200.CloudBackendLabs Lab

- [x] [DONE] Publish a `LearningRequestSubmitted` message to the real Service Bus queue.
- [x] [DONE] Create a local receiver script and complete the queued message.
- [x] [DONE] Exercise `abandon`, `dead_letter`, `defer`, and retrieve a deferred message by sequence number.
- [x] [DONE] Process the message asynchronously with a local Azure Function Service Bus trigger.
- [x] [DONE] Add a topic and separate subscriptions for content-indexing, learning-recommendation, and audit processing.
- [x] [DONE] Add filters so subscriptions receive only relevant event types, while audit receives all events.
- [x] [DONE] Force a processing failure and inspect the dead-letter queue.
- [ ] [ACTIVE] Publish a custom Event Grid event for one loosely coupled content-processing workflow. Local model/handler simulation is complete; Azure custom topic is pending explicit consent.
- [x] [DONE] Write a comparison note: direct HTTP call versus Service Bus versus Event Grid.

## Phase 3 - Secrets And Runtime Configuration

Official objective: implement secure Azure solutions.

### Azure Key Vault

- [x] [DONE] Explain vaults, secrets, secret versions, retrieval, rotation, and least privilege.
- [x] [DONE] Retrieve a secret from application code.
- [ ] [ACTIVE] Use managed identity with Key Vault. The concept and RBAC design are understood; validation from a deployed Azure runtime remains pending.
- [x] [DONE] Rotate a learning secret by creating a new version and confirm code can retrieve the latest and a pinned older version.
- [ ] [NEXT] Explain secret caching and the operational impact of rotation in the configuration-provider lab.
- [ ] [ACTIVE] Diagnose access denied, incorrect URI, missing secret, and expired credential failures. Missing-secret behavior was tested; the remaining cases need scenario review.
- [x] [DONE] Confirm production secrets are not committed to source control: `.env` is ignored and code prints metadata rather than secret values.

### Azure App Configuration

- [x] [DONE] Explain why non-secret settings belong outside source code.
- [x] [DONE] Store and retrieve application settings.
- [x] [DONE] Retrieve `dev` and `prod` App Configuration values from Python with `AzureAppConfigurationClient`.
- [x] [DONE] Organize settings with keys, labels, and environment-specific values.
- [x] [DONE] Explain feature flags as runtime behavior controls rather than authorization controls.
- [x] [DONE] Build a small feature-management lab: load and evaluate global `EnableRecommendations`, then verify both enabled and disabled behavior without changing code.
- [x] [DONE] Integrate App Configuration with a versionless Key Vault reference and resolve it through the Python provider without printing the secret value.
- [x] [DONE] Explain that a Key Vault reference stores a secret URI rather than the secret value.
- [x] [DONE] Refresh configuration without redeployment, including direct selected-key monitoring and a sentinel-triggered full reload.
- [ ] [NEXT] Diagnose missing or incorrectly labeled configuration.

### AI200.CloudBackendLabs Lab

- [ ] [TODO] Validate managed identity access from a selected learning-project runtime.
- [x] [DONE] Move `Learning:DailyMinutes` to App Configuration with `dev` and `prod` labels.
- [x] [DONE] Add and evaluate `EnableRecommendations` for an AI-200 learning feature.
- [x] [DONE] Rotate one learning secret safely and retrieve the intended versions.
- [ ] [TODO] Optionally compare with the existing SmartCertify Key Vault integration for AZ-204 revision.

## Phase 4 - Cosmos DB For NoSQL AI Solutions

Official objective: develop AI solutions by using Azure Cosmos DB for NoSQL.

### SDK And Querying

- [x] [DONE] Explain accounts, databases, containers, items, partition keys, logical partitions, and item IDs.
- [x] [DONE] Connect through the SDK.
- [x] [DONE] Create, read, update, upsert, and delete items.
- [x] [DONE] Perform a point read with the item ID and partition key.
- [x] [DONE] Run parameterized queries through the SDK.
- [x] [DONE] Explain cross-partition query cost.

### Performance And Cost

- [x] [DONE] Explain Request Units (RUs), throughput, latency, throttling, and `429` responses.
- [x] [DONE] Compare provisioned and serverless capacity where relevant.
- [x] [DONE] Inspect RU charge for point reads and queries.
- [ ] [ACTIVE] Design and modify indexing policies.
- [x] [DONE] Explain included and excluded paths.
- [x] [DONE] Compare consistency levels and their tradeoffs.
- [ ] [TODO] Optimize a query and demonstrate reduced RU consumption or latency.

### Embeddings And Vector Search

- [ ] [ACTIVE] Store embeddings with application data.
- [ ] [ACTIVE] Configure a Cosmos DB vector embedding policy.
- [ ] [ACTIVE] Configure an appropriate vector index.
- [ ] [ACTIVE] Configure both vector policy and vector indexing policy.
- [ ] [ACTIVE] Run vector similarity queries for semantic retrieval.
- [x] [DONE] Explain `VectorDistance` usage.
- [x] [DONE] Combine semantic retrieval with metadata filtering.
- [x] [DONE] Compare vector search with ordinary SQL-style filtering.
- [x] [DONE] Explain hybrid retrieval as a supporting concept.

### Change Feed Processor

- [x] [DONE] Explain the change feed, leases, processors, start position, checkpointing, and at-least-once processing.
- [x] [DONE] Detect and handle inserted or updated items.
- [x] [DONE] Implement a real change-feed processor exercise or equivalent change-feed-processing lab.
- [ ] [ACTIVE] Make the handler idempotent.
- [x] [DONE] Diagnose duplicate processing and missing lease-container configuration.

### AI200.CloudBackendLabs Lab

- [ ] [ACTIVE] Add study-content documents to the cost-safe lab container and implement persistence, point reads, partition-key queries, and change-feed processing.
- [ ] [ACTIVE] Store sample study-content embeddings and retrieve semantically similar notes or questions.
- [ ] [ACTIVE] Measure and record RU costs for representative reads and searches.
- [ ] [TODO] Optionally compare with SmartCertify exam-result persistence and change-feed processing for AZ-204 revision.

## Phase 5 - PostgreSQL And Pgvector

Official objective: develop AI solutions by using Azure Database for PostgreSQL.

### SDK, Schema, And Indexing

- [ ] [TODO] Connect and query Azure Database for PostgreSQL from application code.
- [ ] [TODO] Explain secure connection configuration.
- [ ] [TODO] Design tables and choose appropriate data types.
- [ ] [TODO] Enable and use the `pgvector` extension.
- [ ] [TODO] Store embeddings in vector columns.
- [ ] [TODO] Implement vector indexing strategies.
- [ ] [TODO] Explain IVFFlat and HNSW indexing concepts.
- [ ] [TODO] Explain partial indexes for filtered vector workloads.
- [ ] [TODO] Choose the correct operator for cosine, L2, or inner-product search.
- [ ] [TODO] Explain exact versus approximate search tradeoffs.
- [ ] [TODO] Compare index options and their effect on recall, latency, compute, and ingestion.
- [ ] [TODO] Optimize query latency and reduce pgvector compute overhead.

### Vector Workload Operations

- [ ] [TODO] Configure compute, memory, and storage resources for vector workloads.
- [ ] [TODO] Explain compute tier selection for vector workloads.
- [ ] [TODO] Explain memory, storage, and IOPS considerations.
- [ ] [TODO] Run vector similarity search.
- [ ] [TODO] Implement semantic retrieval.
- [ ] [TODO] Implement a small RAG retrieval flow.
- [ ] [TODO] Use metadata filters with vector retrieval.
- [ ] [TODO] Optimize connections for throughput and latency.
- [ ] [TODO] Explain connection pooling.
- [ ] [TODO] Explain PgBouncer and when it helps.
- [ ] [TODO] Measure retrieval latency before and after optimization.

### AI200.CloudBackendLabs Lab

- [ ] [TODO] Create a small course-notes knowledge store in PostgreSQL with `pgvector`.
- [ ] [TODO] Retrieve relevant notes for a learner question with a metadata filter.
- [ ] [TODO] Build a minimal RAG retrieval endpoint without expanding into AI-103 agent topics.
- [ ] [TODO] Record a query plan, index choice, latency result, and connection-pooling note.

## Phase 6 - Azure Managed Redis

Official objective: integrate Azure Managed Redis in AI solutions.

### Cache Operations

- [ ] [TODO] Explain cache-aside behavior and when caching is useful.
- [ ] [TODO] Store and retrieve cached values.
- [ ] [TODO] Configure expiration.
- [ ] [TODO] Implement invalidation.
- [ ] [TODO] Explain stale-data risk, cache misses, cache warming, and key design.
- [ ] [TODO] Compare Redis with a system-of-record database.
- [ ] [TODO] Understand Redis pub/sub and streams as supporting concepts from the AI-200 course.
- [ ] [TODO] Explain RediSearch at a high level.
- [ ] [TODO] Explain Redis modules availability at instance creation.

### Vector Search

- [ ] [TODO] Store vector-compatible content.
- [ ] [TODO] Create a vector index.
- [ ] [TODO] Run similarity searches.
- [ ] [TODO] Run or explain KNN/vector similarity search.
- [ ] [TODO] Explain semantic cache patterns.
- [ ] [TODO] Explain hybrid filtering on text, numeric, or tag fields.
- [ ] [TODO] Compare Redis vector retrieval with Cosmos DB and PostgreSQL vector retrieval.
- [ ] [TODO] Measure latency for a small repeated-query scenario.

### AI200.CloudBackendLabs Lab

- [ ] [TODO] Cache a frequently requested study-summary response.
- [ ] [TODO] Add expiration and explicit invalidation.
- [ ] [TODO] Create a small Redis vector-search experiment for frequently requested semantic matches.

## Phase 7 - Container Images, ACR, And App Service

Official objective: implement container application hosting.

### Docker And Azure Container Registry

- [ ] [TODO] Write and explain a Dockerfile for a SmartCertify service.
- [ ] [TODO] Use a multi-stage build where appropriate.
- [ ] [TODO] Build and run the image locally.
- [ ] [TODO] Explain registry repositories, images, tags, versions, and digests.
- [ ] [TODO] Create or revalidate an Azure Container Registry (ACR).
- [ ] [TODO] Authenticate to ACR securely.
- [ ] [TODO] Push, pull, version, list, and manage images in ACR.
- [ ] [TODO] Explain why immutable version tags are useful.

### ACR Tasks

- [ ] [TODO] Explain ACR Tasks and when cloud builds are useful.
- [ ] [TODO] Compare ACR quick tasks, triggered tasks, and multi-step tasks.
- [ ] [TODO] Build an image with an ACR Task.
- [ ] [TODO] Run an image built through ACR Tasks.
- [ ] [TODO] Explain automated rebuild triggers as a supporting concept.

### App Service Containers

- [ ] [TODO] Deploy a container to Azure App Service.
- [ ] [TODO] Configure environment variables.
- [ ] [TODO] Supply secrets securely.
- [ ] [TODO] Explain App Service environment-variable injection for Linux/custom containers.
- [ ] [TODO] Explain Key Vault references for App Service app settings and connection strings.
- [ ] [TODO] Explain managed-identity-friendly container deployment patterns.
- [ ] [TODO] Diagnose startup, port, image-pull, and configuration failures.

### AI200.CloudBackendLabs Lab

- [ ] [TODO] Containerize one selected API after its backend behavior is stable.
- [ ] [TODO] Publish a versioned image to the existing ACR.
- [ ] [TODO] Build the same image through an ACR Task.
- [ ] [TODO] Deploy it to App Service and verify a health endpoint.

## Phase 8 - Azure Container Apps And KEDA

Official objective: implement container-orchestrated solutions.

### Azure Container Apps

- [ ] [TODO] Explain Container Apps environments, apps, revisions, replicas, ingress, and secrets.
- [ ] [TODO] Compare single-revision and multiple-revision modes.
- [ ] [TODO] Deploy an application to Azure Container Apps.
- [ ] [TODO] Configure its environment.
- [ ] [TODO] Manage revisions.
- [ ] [TODO] Split traffic between revisions as a supporting release-management concept.
- [ ] [TODO] Explain that Container Apps revisions are immutable snapshots.
- [ ] [TODO] Configure environment variables and secrets.
- [ ] [TODO] Configure health probes as a supporting operational concept.
- [ ] [TODO] Inspect logs and diagnose a failed revision.

### KEDA Scaling

- [ ] [TODO] Explain event-driven scaling and KEDA.
- [ ] [TODO] Compare HTTP-based scaling with event-source scaling.
- [ ] [TODO] Configure a Container Apps scale rule.
- [ ] [TODO] Scale a worker based on a Service Bus queue.
- [ ] [TODO] Configure or explain Service Bus-driven KEDA scale rules.
- [ ] [TODO] Explain minimum replicas, maximum replicas, polling, and scale-to-zero tradeoffs.
- [ ] [TODO] Observe replicas scale up and down during a controlled test.

### AI200.CloudBackendLabs Lab

- [ ] [TODO] Deploy the selected API or worker to Container Apps.
- [ ] [TODO] Create a second revision and verify revision behavior.
- [ ] [TODO] Configure Service Bus-driven scaling for a background worker.
- [ ] [TODO] Record logs and scale observations.

## Phase 9 - Azure Kubernetes Service

Official objective: deploy and manage applications to AKS by using manifest files and troubleshoot solutions.

### AKS Concepts

- [ ] [TODO] Explain clusters, nodes, node pools, namespaces, pods, deployments, services, replicas, and ingress.
- [ ] [TODO] Explain the purpose of Kubernetes manifest files.
- [ ] [TODO] Write and apply a deployment manifest.
- [ ] [TODO] Write and apply a service manifest.
- [ ] [TODO] Configure image references, ports, environment variables, and secrets.
- [ ] [TODO] Perform a controlled update and rollback.
- [ ] [TODO] Explain readiness and liveness probes.
- [ ] [TODO] Explain startup probes.
- [ ] [TODO] Tie startup, readiness, and liveness probes to rollout health and restart troubleshooting.
- [ ] [TODO] Inspect pods, logs, events, and service connectivity.
- [ ] [TODO] Diagnose image-pull, crash-loop, probe, configuration, and networking failures.
- [ ] [TODO] Compare AKS with Container Apps and App Service for a given scenario.

### AI200.CloudBackendLabs Lab

- [ ] [TODO] Deploy one small learning-project component to AKS using manifests.
- [ ] [TODO] Verify end-to-end connectivity.
- [ ] [TODO] Trigger and diagnose one controlled deployment failure.
- [ ] [TODO] Record the commands and the platform-comparison notes.

## Phase 10 - OpenTelemetry, Logs, Metrics, And KQL

Official objective: monitor and troubleshoot Azure solutions.

### OpenTelemetry

- [ ] [TODO] Explain traces, spans, parent-child relationships, context propagation, metrics, and logs.
- [ ] [TODO] Instrument a service with OpenTelemetry SDKs.
- [ ] [TODO] Add useful attributes without leaking secrets or personal data.
- [ ] [TODO] Create a custom span around a meaningful operation.
- [ ] [TODO] Propagate trace context across a distributed workflow.
- [ ] [TODO] Inspect an end-to-end trace through API, message, Function, and data access steps.
- [ ] [TODO] Build a real distributed trace across API, queue, Function, and data store.
- [ ] [TODO] Diagnose a slow or failed operation from trace data.

### KQL And Azure Monitor

- [ ] [TODO] Explain the purpose of Kusto Query Language (KQL).
- [ ] [TODO] Write KQL queries to filter, project, sort, summarize, and group telemetry.
- [ ] [TODO] Write several KQL queries in Log Analytics for the distributed workflow.
- [ ] [TODO] Query logs for errors and exceptions.
- [ ] [TODO] Query request and dependency latency.
- [ ] [TODO] Query custom dimensions and correlation identifiers.
- [ ] [TODO] Analyze metrics.
- [ ] [TODO] Build a small workbook or dashboard as a supporting operational concept.
- [ ] [TODO] Create an alert for a meaningful failure condition as a supporting operational concept.
- [ ] [TODO] Diagnose AKS and Container Apps issues from logs, events, and end-to-end connectivity.

### AI200.CloudBackendLabs Lab

- [ ] [TODO] Trace a learning request through the selected asynchronous backend workflow.
- [ ] [TODO] Write a saved KQL revision sheet with common troubleshooting queries.
- [ ] [TODO] Create one dashboard or workbook and one alert.
- [ ] [TODO] Perform a troubleshooting drill and record the diagnosis path.

## Phase 11 - Official Exam Objective Crosscheck

This section mirrors every bullet from the Microsoft AI-200 study guide. Complete it only after the related learning phase and labs are finished.

### Develop Containerized Solutions On Azure - 20-25%

#### Implement Container Application Hosting

- [ ] [TODO] Build, store, version, and manage container images by using Azure Container Registry.
- [ ] [TODO] Build and run images by using Azure Container Registry Tasks.
- [ ] [TODO] Deploy containers to Azure App Service, including environment variables and secrets.

#### Implement Container-Orchestrated Solutions

- [ ] [TODO] Deploy applications to Azure Container Apps, including environment configuration and revision management.
- [ ] [TODO] Implement event-driven scaling with KEDA in Container Apps.
- [ ] [TODO] Deploy and manage applications to AKS by using manifest files.
- [ ] [TODO] Monitor and troubleshoot AKS and Container Apps using logs, events, and end-to-end connectivity.

### Develop AI Solutions By Using Azure Data Management Services - 25-30%

#### Azure Cosmos DB For NoSQL

- [ ] [TODO] Connect through the SDK and run queries.
- [ ] [TODO] Optimize query performance and RU consumption using indexing policies and consistency levels.
- [ ] [TODO] Store and retrieve embeddings and execute vector similarity search for semantic retrieval.
- [ ] [TODO] Implement a change feed processor for new or updated items.

#### Azure Database For PostgreSQL

- [ ] [TODO] Connect and query through SDKs.
- [ ] [TODO] Model schemas and indexing strategies, including tables and appropriate data types.
- [ ] [TODO] Optimize query latency and reduce pgvector compute overhead with indexing strategies.
- [ ] [TODO] Configure compute, memory, and storage for vector workloads.
- [ ] [TODO] Store embeddings, run vector similarity search, perform semantic retrieval, and implement RAG with metadata filters.
- [ ] [TODO] Optimize connections to improve throughput and minimize latency.

#### Azure Managed Redis

- [ ] [TODO] Implement data operations, including caching, expiration, and invalidation.
- [ ] [TODO] Implement vector indexing for similarity search.

### Connect To And Consume Azure Services - 20-25%

#### Event- And Message-Based Solutions

- [ ] [TODO] Queue and process backend operations with Azure Service Bus, including messages, topics, subscriptions, and dead-letter handling.
- [ ] [TODO] Implement event-driven workflows with Azure Event Grid, including filters, custom events, and retries.

#### Azure Functions

- [ ] [TODO] Build serverless APIs with triggers and bindings.
- [ ] [TODO] Configure and deploy Function Apps.

### Secure, Monitor, Troubleshoot Azure Solutions - 20-25%

#### Secure Azure Solutions

- [ ] [TODO] Secure secrets with Azure Key Vault, including rotation and retrieval.
- [ ] [TODO] Store and retrieve configuration with Azure App Configuration.

#### Monitor And Troubleshoot

- [ ] [TODO] Trace distributed systems by using OpenTelemetry SDKs.
- [ ] [TODO] Write KQL queries to analyze logs and metrics.

## Official Course Syllabus Crosscheck

Use the [AI-200T00-A course page](https://learn.microsoft.com/en-us/training/courses/ai-200t00) to revisit the official syllabus. Our reordered phases must still cover every official course learning path:

- [ ] [TODO] Implement container application hosting on Azure.
- [ ] [TODO] Deploy and manage apps on Azure Container Apps.
- [ ] [TODO] Deploy and monitor apps on Azure Kubernetes Service.
- [ ] [TODO] Develop AI solutions with Azure Cosmos DB.
- [ ] [TODO] Develop AI solutions with Azure Database for PostgreSQL.
- [ ] [TODO] Enhance AI solutions with Azure Managed Redis.
- [ ] [TODO] Integrate backend services for AI solutions.
- [ ] [TODO] Manage app secrets and configuration.
- [ ] [TODO] Observe and troubleshoot apps.

## Scenario Comparison Checklist

- [x] [DONE] Choose between direct HTTP, Azure Service Bus, and Azure Event Grid for a scenario at current sprint level.
- [x] [DONE] Choose between a queue and a topic with subscriptions at current sprint level.
- [ ] [TODO] Choose between App Service containers, Container Apps, and AKS.
- [ ] [TODO] Choose between Cosmos DB, PostgreSQL with pgvector, and Azure Managed Redis for an AI data requirement.
- [ ] [TODO] Choose an indexing, consistency, and RU optimization approach for a Cosmos DB scenario.
- [ ] [TODO] Choose a pgvector indexing and connection optimization approach.
- [ ] [TODO] Choose an expiration and invalidation approach for cached data.
- [ ] [TODO] Choose Key Vault versus App Configuration for a setting.
- [ ] [TODO] Choose traces, logs, metrics, and KQL queries for a troubleshooting scenario.

## Final Readiness Gate

- [ ] [TODO] Every official objective in Phase 11 is checked.
- [ ] [TODO] Every official course path in the syllabus crosscheck is checked.
- [ ] [TODO] Every scenario comparison can be answered with a reason.
- [ ] [TODO] Every SmartCertify lab has a short revision note and verification record.
- [ ] [TODO] At least one controlled failure was diagnosed in each major domain.
- [ ] [TODO] Python companion labs were completed where the Microsoft course expects Python fluency.
- [ ] [TODO] The live [AI-200 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-200) was reviewed again for updates before scheduling the exam.

## Career And Portfolio Alignment

The career goal is to grow from full-stack .NET developer into an Azure AI cloud backend developer who can design, build, secure, deploy, and troubleshoot AI-ready cloud systems. AI-200 stays first. AI-103 comes next. Other skills are parked until they support that path.

### AI-200 Portfolio Project Outcome

- [ ] [ACTIVE] Build one coherent project, not disconnected theory notes: API -> Service Bus -> Function -> data/vector store -> observability -> deployment.
- [ ] [ACTIVE] Keep the current Python project focused on AI-200 labs, while using SmartCertify only as an AZ-204 revision reference.
- [ ] [TODO] Add a simple architecture diagram when the first full workflow is working.
- [ ] [TODO] Add a project README that explains architecture, commands, Azure resources, configuration, cost notes, and cleanup steps.
- [ ] [TODO] Add troubleshooting notes for each major domain: messaging, Functions, data, security/configuration, containers, and observability.
- [ ] [TODO] Add portfolio proof: screenshots, CLI verification, test output, and short scenario decision notes.

### Parked Until After AI-200

- [ ] [TODO] AI-103: Azure AI Foundry, Azure OpenAI, agents, RAG, tools/function calling, evaluations, multimodal apps, and responsible AI.
- [ ] [TODO] Architecture path: AZ-305-style design decisions, only after AI-200 core implementation is strong.
- [ ] [TODO] DevOps/platform path: AZ-400, CI/CD hardening, infrastructure-as-code depth, and release governance.
- [ ] [TODO] Data/AI platform path: Databricks, MLflow/MLOps, data engineering, and larger-scale evaluation pipelines.
- [ ] [TODO] .NET modernization path: .NET Aspire, deeper cloud-native .NET, and applying selected AI-200 patterns back into SmartCertify.

## Later Track - AI-103

AI-103 is a separate later track: Developing AI Apps and Agents on Azure. It should start only after this AI-200 backend foundation is mastered. Agent development, generative AI application design, and the deeper AI-103 objectives are intentionally not mixed into this checklist.
