import azure.functions as func
from fastmcp import FastMCP

mcp = FastMCP("Calculator MCP Server")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


# Stateless JSON mode is a simple fit for request/response serverless use.
# path is the full public route: host.json sets routePrefix to "", so nothing is
# added in front of it. The endpoint is https://<host>/api/mcp
mcp_asgi_app = mcp.http_app(
    path="/api/mcp",
    transport="http",
    stateless_http=True,
    json_response=True,
)

app = func.AsgiFunctionApp(
    app=mcp_asgi_app,
    http_auth_level=func.AuthLevel.ANONYMOUS,
)
