from mcp.server.fastmcp import FastMCP
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Initialize MCP
mcp = FastMCP("Demo-Server", stateless_http=True)

# Google Drive auth
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
SERVICE_ACCOUNT_FILE = "plated-hearth-87904-5366e4b17b7c.json"
creds = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES
)
service = build("drive", "v3", credentials=creds)
print("Google Drive API client initialized")

# --- Tools go here ---

@mcp.tool(description="List files from Google Drive")
def list_drive_files(page_size: int = 10):
    results = (
        service.files()
        .list(pageSize=page_size, fields="files(id, name)")
        .execute()
    )
    print(results)
    items = results.get("files", [])
    return items


@mcp.tool(description="Addition and substraction")
def add(a: int, b: int) -> int:
    return a + b

# --- Start MCP server ---
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
