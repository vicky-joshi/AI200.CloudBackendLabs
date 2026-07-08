# AI200.CloudBackendLabs

Focused Python labs for mastering AI-200: Developing AI Cloud Solutions on Azure.

This is intentionally a small backend project. Each AI-200 phase will add one understandable capability before we move to the next service...

## Scenario #

The project will grow into a study-content backend:

1. Accept study content and learning requests.
2. Process work asynchronously with Azure Functions, Service Bus, and Event Grid.
3. Store and retrieve AI-ready data with Cosmos DB, PostgreSQL with `pgvector`, and Azure Managed Redis.
4. Secure configuration with Key Vault and App Configuration.
5. Package and deploy the services with Docker, ACR, App Service, Container Apps, KEDA, and AKS.
6. Trace and troubleshoot the workflow with OpenTelemetry and KQL.

## First Run

```powershell
cd AI200.CloudBackendLabs
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m uvicorn ai200_cloud_backend_labs.main:app --reload
```

Open `http://127.0.0.1:8000/health`.

## Test

```powershell
python -m pytest
```

## Learning Rule

Azure packages are added only when their phase begins. For each service, record:

- What problem it solves.
- When to use it and when not to use it.
- Authentication and configuration.
- A positive test.
- A controlled failure and diagnosis.
- Cost and exam notes.

