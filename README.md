# Deployment-FastMCP-FunctionApp

A small calculator MCP server built with [FastMCP](https://gofastmcp.com) and hosted on Azure Functions (Python). It exposes four tools over streamable HTTP: `add`, `subtract`, `multiply` and `divide`.

For the full walkthrough, including the Azure Portal steps, see the [deployment guide (PDF)](FastMCP_Azure_Functions_Sequential_Deployment_Guide.pdf).

## Project structure

| Path | Purpose |
| --- | --- |
| `fastmcp-azure-function/function_app.py` | MCP tools and the Azure Functions ASGI wrapper |
| `fastmcp-azure-function/host.json` | Functions host settings (route prefix is empty) |
| `fastmcp-azure-function/requirements.txt` | Pinned dependencies |
| `fastmcp-azure-function/test_client.py` | Lists the tools and calls each one |

## Prerequisites

- Python 3.11
- Azure Functions Core Tools v4
- Azure CLI and an Azure subscription (for deployment only)

## Run locally

The commands below are for Windows PowerShell.

```powershell
git clone https://github.com/satyajeet-b3-fde/Deployment-FastMCP-FunctionApp.git
cd Deployment-FastMCP-FunctionApp/fastmcp-azure-function

py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `local.settings.json` in the same folder. It is not in the repository because it can hold secrets.

```json
{
  "IsEncrypted": false,
  "Values": {
    "FUNCTIONS_WORKER_RUNTIME": "python",
    "AzureWebJobsStorage": ""
  }
}
```

Start the host:

```powershell
func start
```

The endpoint is `http://localhost:7071/api/mcp`. In a second terminal, activate the virtual environment and run the test client:

```powershell
python test_client.py
```

## Deploy to Azure

Create a Python 3.11 Function App on Linux first (steps 7 to 9 of the guide). Then, from `fastmcp-azure-function`:

```powershell
az login
az account set --subscription "<subscription-name-or-id>"
func azure functionapp publish <function-app-name>
```

Test the deployed endpoint, using the default domain from the Function App's Overview page:

```powershell
python test_client.py https://<default-domain>/api/mcp
```

## Route configuration

The public route is `/api/mcp`. It is set in full by `path="/api/mcp"` in `function_app.py`, and `routePrefix` is empty in `host.json` so that nothing is added in front of it. The PDF guide shows an earlier version with `path="/"` and no `routePrefix`; use the files in this repository. If you get a 404, check these two settings first.

## Security

The sample allows anonymous access to keep the lab simple. Before real use, change `http_auth_level` to `func.AuthLevel.FUNCTION` in `function_app.py`, republish, and pass the function key:

```powershell
python test_client.py https://<default-domain>/api/mcp <function-key>
```

Do not commit keys to Git. For enterprise use, put the endpoint behind Microsoft Entra ID or Azure API Management.
