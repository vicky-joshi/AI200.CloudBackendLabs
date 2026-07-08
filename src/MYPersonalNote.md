# FastAPI Lifespan, @asynccontextmanager, and yield

## 1. What is lifespan in FastAPI?

`lifespan` is FastAPI's startup and shutdown lifecycle function.

It is used when we want to:

- Create something once when the app starts
- Reuse it while the app is running
- Close/cleanup it when the app stops

Example use cases:

- Load Azure App Configuration
- Create database connection
- Create cache client
- Create Azure SDK clients
- Load feature flags
- Close resources on shutdown

---

## 2. What is @asynccontextmanager?

`@asynccontextmanager` converts an async function with `yield` into a proper async context manager.

FastAPI needs this pattern for lifespan:

```python
from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # startup code

    yield

    # shutdown code

##########################################
3. What is yield here?

yield separates startup and shutdown code.

Before yield = startup code

yield = app is running

After yield = shutdown/cleanup code

Example:

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    print("App starting")

    yield

    print("App stopping")

Flow:

FastAPI starts
↓
"App starting" runs
↓
yield reached
↓
FastAPI serves requests
↓
FastAPI stops
↓
"App stopping" runs
4. Is yield mandatory with @asynccontextmanager?

Yes.

If we use @asynccontextmanager, then we must use yield inside the function.

Correct:

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    print("Startup")

    yield

    print("Shutdown")

Wrong:

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    print("Startup")

Why wrong?

Because @asynccontextmanager expects a yield point. Without yield, it does not know where startup ends and shutdown begins.

5. Is @asynccontextmanager mandatory with yield?

For FastAPI lifespan, yes, normally use both together.

Wrong:

async def lifespan(app: FastAPI):
    print("Startup")
    yield
    print("Shutdown")

This is only an async generator, not a proper FastAPI lifespan context manager.

Correct:

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Startup")
    yield
    print("Shutdown")
###########################################
Add a new custom value named runtime_configuration inside app.state 
app.state.runtime_configuration = runtime_configuration
##################################
**FastAPI is like ASP.NET Core Web API, but in Python.**

It is a Python framework used to build:

```text
REST APIs
HTTP endpoints
backend services
microservices
health checks
webhooks
```

---

# 1. FastAPI in one line

```text
FastAPI is a Python framework for creating web APIs, similar to ASP.NET Core Web API in .NET.
```

Example FastAPI code:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "healthy"}
```

This creates an API endpoint:

```text
GET /health
```

Same concept in .NET:

```csharp
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/health", () =>
{
    return Results.Ok(new { status = "healthy" });
});

app.Run();
```

Both do the same thing.

---

# 2. FastAPI vs ASP.NET Core comparison

| Concept                      | FastAPI / Python                     | ASP.NET Core / .NET                      |
| ---------------------------- | ------------------------------------ | ---------------------------------------- |
| Web framework                | FastAPI                              | ASP.NET Core Web API                     |
| App object                   | `app = FastAPI()`                    | `var app = builder.Build()`              |
| Endpoint                     | `@app.get("/health")`                | `app.MapGet("/health", ...)`             |
| Controller/action equivalent | Python function                      | Controller action / Minimal API handler  |
| Request model                | Pydantic model                       | C# DTO / request model                   |
| Validation                   | Pydantic                             | Data annotations / model validation      |
| Config                       | `.env`, environment vars, App Config | `appsettings.json`, env vars, App Config |
| Startup                      | `lifespan()`                         | `Program.cs`                             |
| Dependency injection         | `Depends(...)`                       | Built-in DI container                    |
| Run server                   | Uvicorn                              | Kestrel                                  |
| Swagger                      | Automatic                            | Swagger/OpenAPI via Swashbuckle          |

---

# 3. `app = FastAPI()` means what?

```python
app = FastAPI()
```

This creates the FastAPI application object.

In .NET, similar idea is:

```csharp
var app = builder.Build();
```

This `app` is where you register routes/endpoints.

FastAPI:

```python
@app.get("/health")
def health():
    return {"status": "healthy"}
```

.NET:

```csharp
app.MapGet("/health", () =>
{
    return new { status = "healthy" };
});
```

---

# 4. Route decorator vs .NET endpoint mapping

FastAPI uses decorators:

```python
@app.get("/students")
def get_students():
    return ["Bob", "Alice"]
```

Meaning:

```text
When GET /students is called, run get_students function.
```

.NET minimal API:

```csharp
app.MapGet("/students", () =>
{
    return new[] { "Bob", "Alice" };
});
```

Same concept.

---

# 5. POST API comparison

## FastAPI

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ExamResult(BaseModel):
    student: str
    score: int
    passed: bool


@app.post("/exam-result")
def submit_exam_result(result: ExamResult):
    return {
        "message": "Exam result received",
        "student": result.student,
        "score": result.score,
    }
```

## .NET

```csharp
public class ExamResult
{
    public string Student { get; set; }
    public int Score { get; set; }
    public bool Passed { get; set; }
}

app.MapPost("/exam-result", (ExamResult result) =>
{
    return Results.Ok(new
    {
        message = "Exam result received",
        student = result.Student,
        score = result.Score
    });
});
```

Same idea:

```text
Client sends JSON
        ↓
Framework converts JSON into object/model
        ↓
Your function receives typed model
        ↓
You process and return response
```

---

# 6. Pydantic model vs C# DTO

FastAPI commonly uses Pydantic:

```python
class ExamResult(BaseModel):
    student: str
    score: int
    passed: bool
```

This is like C# DTO:

```csharp
public class ExamResult
{
    public string Student { get; set; }
    public int Score { get; set; }
    public bool Passed { get; set; }
}
```

Both define the shape of incoming JSON.

Example JSON:

```json
{
  "student": "Bob",
  "score": 85,
  "passed": true
}
```

FastAPI/Pydantic validates it automatically.

If `score` is wrong type or required field is missing, FastAPI returns validation error, commonly HTTP `422`.

---

# 7. Swagger in FastAPI

FastAPI gives Swagger automatically.

If app is running at:

```text
http://localhost:8000
```

Swagger is usually:

```text
http://localhost:8000/docs
```

This is similar to .NET Swagger UI:

```text
/swagger
```

So:

```text
FastAPI /docs = ASP.NET Core /swagger
```

---

# 8. How FastAPI runs

FastAPI itself is the framework, but it needs a server to run.

Usually server is:

```text
Uvicorn
```

Command:

```powershell
python -m uvicorn ai200_cloud_backend_labs.main:app --reload
```

Meaning:

```text
ai200_cloud_backend_labs.main = Python module/file
app = FastAPI object inside that file
--reload = restart automatically when code changes
```

.NET equivalent:

```powershell
dotnet run
```

Behind the scenes:

```text
FastAPI uses Uvicorn
ASP.NET Core uses Kestrel
```

---

# 9. FastAPI is not Azure Functions

Important difference:

| FastAPI                          | Azure Functions                            |
| -------------------------------- | ------------------------------------------ |
| Full web API framework           | Serverless function runtime                |
| Runs continuously as web app/API | Runs function triggers                     |
| Uses Uvicorn                     | Uses Azure Functions host                  |
| Endpoint with `@app.get`         | HTTP trigger with `@app.route`             |
| Good for APIs/microservices      | Good for event-driven/serverless workloads |

FastAPI example:

```python
@app.get("/health")
def health():
    return {"status": "healthy"}
```

Azure Functions Python HTTP trigger:

```python
@app.route(route="health", methods=["GET"])
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse("Healthy", status_code=200)
```

They look similar, but they are different frameworks.

---

# 10. How it maps to your .NET knowledge

Since you know .NET, remember this:

```text
FastAPI = ASP.NET Core Web API

Pydantic model = DTO/request model

@app.get / @app.post = app.MapGet / app.MapPost or controller action

Uvicorn = Kestrel-like server

main.py = startup/API definition file

lifespan = startup/shutdown setup like Program.cs

app.state = app-level shared storage, somewhat like singleton/DI storage

Depends = dependency injection style
```

---

# 11. Where does FastAPI fit in real microservices?

A Python microservice can be built with FastAPI like this:

```text
Client / Frontend
        ↓ HTTP
FastAPI service
        ↓
Service Bus / Cosmos DB / App Configuration / Key Vault
```

Similar .NET microservice:

```text
Client / Frontend
        ↓ HTTP
ASP.NET Core Web API
        ↓
Service Bus / Cosmos DB / App Configuration / Key Vault
```

So FastAPI is used when your microservice is written in Python.

---

# Final memory

```text
FastAPI is Python's modern Web API framework.

If ASP.NET Core Web API is how you build APIs in .NET,
FastAPI is one popular way to build APIs in Python.

main.py creates the app.
@app.get / @app.post create endpoints.
Pydantic models validate requests.
Uvicorn runs the app.
Swagger comes automatically at /docs.
##########################################33333
SQL database → Cosmos DB database
SQL table → Cosmos DB container
SQL row → Cosmos DB item
Cosmos DB items are normally stored as JSON documents.
####################################
not sure but might be partition key act as primary key for that table in cosmons db




9:24 AM






Not exactly. A partition key is not the primary key.
id identifies an item.
The partition key groups related items and distributes data/workload across partitions.
Together, id + partition-key value uniquely identify an item.
##############################
create_item → create only; duplicate causes conflict
upsert_item → create or update
replace_item → update only; item must already exist
################################
