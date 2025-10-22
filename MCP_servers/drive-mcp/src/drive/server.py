"""Google Drive MCP Server.

This server provides tools for interacting with Google Drive API.
"""

import asyncio
import json
import logging
import os
from pathlib import Path
from typing import Any

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload
from mcp.server import Server
from mcp.types import Tool, TextContent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# OAuth 2.0 scopes for Google Drive
SCOPES = [
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/drive.file",
    "https://www.googleapis.com/auth/drive.metadata",
]

# Initialize MCP server
server = Server("drive")


def get_drive_service():
    """Authenticate and return Google Drive service."""
    creds = None
    credentials_path = os.environ.get("GOOGLE_CREDENTIALS_PATH")

    if not credentials_path:
        raise ValueError("GOOGLE_CREDENTIALS_PATH environment variable not set")

    credentials_dir = Path(credentials_path).parent
    token_path = credentials_dir / "token-drive.json"

    # Load existing token
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    # Refresh or create new credentials
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                credentials_path, SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save the credentials
        with open(token_path, "w") as token:
            token.write(creds.to_json())

    return build("drive", "v3", credentials=creds)


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available Drive tools."""
    return [
        Tool(
            name="list-files",
            description="List files and folders in Google Drive with optional filtering",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query (e.g., \"name contains 'report'\" or \"mimeType='application/pdf'\")",
                    },
                    "pageSize": {
                        "type": "number",
                        "description": "Number of files to return (default: 100, max: 1000)",
                    },
                    "orderBy": {
                        "type": "string",
                        "description": "Sort order (e.g., 'modifiedTime desc', 'name', 'createdTime')",
                    },
                    "folderId": {
                        "type": "string",
                        "description": "List files only in this folder (folder ID)",
                    },
                },
            },
        ),
        Tool(
            name="create-folder",
            description="Create a new folder in Google Drive",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Name of the folder to create",
                    },
                    "parentId": {
                        "type": "string",
                        "description": "Parent folder ID (optional, defaults to root)",
                    },
                },
                "required": ["name"],
            },
        ),
        Tool(
            name="move-file",
            description="Move a file or folder to a different location",
            inputSchema={
                "type": "object",
                "properties": {
                    "fileId": {
                        "type": "string",
                        "description": "ID of the file or folder to move",
                    },
                    "newParentId": {
                        "type": "string",
                        "description": "ID of the new parent folder",
                    },
                },
                "required": ["fileId", "newParentId"],
            },
        ),
        Tool(
            name="share-file",
            description="Share a file or folder with specific permissions. Returns shareable link.",
            inputSchema={
                "type": "object",
                "properties": {
                    "fileId": {
                        "type": "string",
                        "description": "ID of the file or folder to share",
                    },
                    "email": {
                        "type": "string",
                        "description": "Email address to share with (optional for link sharing)",
                    },
                    "role": {
                        "type": "string",
                        "description": "Permission role: reader, writer, commenter, or owner",
                        "enum": ["reader", "writer", "commenter", "owner"],
                    },
                    "type": {
                        "type": "string",
                        "description": "Permission type: user, group, domain, or anyone",
                        "enum": ["user", "group", "domain", "anyone"],
                    },
                },
                "required": ["fileId", "role", "type"],
            },
        ),
        Tool(
            name="search-files",
            description="Search for files using full-text search",
            inputSchema={
                "type": "object",
                "properties": {
                    "searchTerm": {
                        "type": "string",
                        "description": "Text to search for in file names and content",
                    },
                    "pageSize": {
                        "type": "number",
                        "description": "Number of results to return (default: 100)",
                    },
                },
                "required": ["searchTerm"],
            },
        ),
        Tool(
            name="get-file-metadata",
            description="Get detailed metadata for a specific file or folder",
            inputSchema={
                "type": "object",
                "properties": {
                    "fileId": {
                        "type": "string",
                        "description": "ID of the file or folder",
                    },
                    "fields": {
                        "type": "string",
                        "description": "Comma-separated fields to retrieve (default: all common fields)",
                    },
                },
                "required": ["fileId"],
            },
        ),
        Tool(
            name="delete-file",
            description="Delete a file or folder (moves to trash)",
            inputSchema={
                "type": "object",
                "properties": {
                    "fileId": {
                        "type": "string",
                        "description": "ID of the file or folder to delete",
                    },
                },
                "required": ["fileId"],
            },
        ),
        Tool(
            name="list-permissions",
            description="List all permissions for a file or folder",
            inputSchema={
                "type": "object",
                "properties": {
                    "fileId": {
                        "type": "string",
                        "description": "ID of the file or folder",
                    },
                },
                "required": ["fileId"],
            },
        ),
        Tool(
            name="remove-permission",
            description="Remove a specific permission from a file or folder",
            inputSchema={
                "type": "object",
                "properties": {
                    "fileId": {
                        "type": "string",
                        "description": "ID of the file or folder",
                    },
                    "permissionId": {
                        "type": "string",
                        "description": "ID of the permission to remove",
                    },
                },
                "required": ["fileId", "permissionId"],
            },
        ),
        Tool(
            name="download-file",
            description="Get download link and metadata for a file",
            inputSchema={
                "type": "object",
                "properties": {
                    "fileId": {
                        "type": "string",
                        "description": "ID of the file to download",
                    },
                },
                "required": ["fileId"],
            },
        ),
        Tool(
            name="upload-file",
            description="Upload a file to Google Drive, optionally to a specific folder",
            inputSchema={
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Local file path to upload",
                    },
                    "name": {
                        "type": "string",
                        "description": "Name for the file in Drive (optional, uses filename if not provided)",
                    },
                    "parent_id": {
                        "type": "string",
                        "description": "Parent folder ID (optional, uploads to root if not provided)",
                    },
                    "mime_type": {
                        "type": "string",
                        "description": "MIME type of the file (optional, auto-detected if not provided)",
                    },
                },
                "required": ["file_path"],
            },
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls for Drive operations."""
    try:
        service = get_drive_service()

        if name == "list-files":
            return await handle_list_files(service, arguments)
        elif name == "create-folder":
            return await handle_create_folder(service, arguments)
        elif name == "move-file":
            return await handle_move_file(service, arguments)
        elif name == "share-file":
            return await handle_share_file(service, arguments)
        elif name == "search-files":
            return await handle_search_files(service, arguments)
        elif name == "get-file-metadata":
            return await handle_get_file_metadata(service, arguments)
        elif name == "delete-file":
            return await handle_delete_file(service, arguments)
        elif name == "list-permissions":
            return await handle_list_permissions(service, arguments)
        elif name == "remove-permission":
            return await handle_remove_permission(service, arguments)
        elif name == "download-file":
            return await handle_download_file(service, arguments)
        elif name == "upload-file":
            return await handle_upload_file(service, arguments)
        else:
            raise ValueError(f"Unknown tool: {name}")

    except HttpError as error:
        logger.error(f"Drive API error: {error}")
        return [TextContent(type="text", text=f"Error: {error}")]
    except Exception as error:
        logger.error(f"Unexpected error: {error}")
        return [TextContent(type="text", text=f"Error: {error}")]


async def handle_list_files(service, arguments: dict) -> list[TextContent]:
    """Handle list-files tool."""
    query = arguments.get("query", "")
    page_size = min(arguments.get("pageSize", 100), 1000)
    order_by = arguments.get("orderBy", "modifiedTime desc")
    folder_id = arguments.get("folderId")

    # Build query
    if folder_id:
        if query:
            query = f"'{folder_id}' in parents and ({query})"
        else:
            query = f"'{folder_id}' in parents"

    # Execute request
    results = service.files().list(
        q=query if query else None,
        pageSize=page_size,
        orderBy=order_by,
        fields="files(id, name, mimeType, size, modifiedTime, createdTime, owners, shared, webViewLink)",
    ).execute()

    files = results.get("files", [])

    if not files:
        return [TextContent(type="text", text="No files found.")]

    # Format output
    output = f"Found {len(files)} file(s):\n\n"
    for file in files:
        file_type = "📁" if file.get("mimeType") == "application/vnd.google-apps.folder" else "📄"
        output += f"{file_type} {file['name']}\n"
        output += f"  ID: {file['id']}\n"
        output += f"  Type: {file.get('mimeType', 'unknown')}\n"
        output += f"  Modified: {file.get('modifiedTime', 'unknown')}\n"
        if file.get("size"):
            output += f"  Size: {int(file['size']):,} bytes\n"
        if file.get("webViewLink"):
            output += f"  Link: {file['webViewLink']}\n"
        output += "\n"

    return [TextContent(type="text", text=output)]


async def handle_create_folder(service, arguments: dict) -> list[TextContent]:
    """Handle create-folder tool."""
    name = arguments["name"]
    parent_id = arguments.get("parentId")

    file_metadata = {
        "name": name,
        "mimeType": "application/vnd.google-apps.folder",
    }

    if parent_id:
        file_metadata["parents"] = [parent_id]

    folder = service.files().create(
        body=file_metadata,
        fields="id, name, webViewLink"
    ).execute()

    output = f"✅ Created folder: {folder['name']}\n"
    output += f"ID: {folder['id']}\n"
    output += f"Link: {folder.get('webViewLink', 'N/A')}"

    return [TextContent(type="text", text=output)]


async def handle_move_file(service, arguments: dict) -> list[TextContent]:
    """Handle move-file tool."""
    file_id = arguments["fileId"]
    new_parent_id = arguments["newParentId"]

    # Retrieve current parents
    file = service.files().get(
        fileId=file_id,
        fields="parents, name"
    ).execute()

    previous_parents = ",".join(file.get("parents", []))

    # Move file
    updated_file = service.files().update(
        fileId=file_id,
        addParents=new_parent_id,
        removeParents=previous_parents,
        fields="id, name, parents, webViewLink"
    ).execute()

    output = f"✅ Moved: {updated_file['name']}\n"
    output += f"ID: {updated_file['id']}\n"
    output += f"New location: {updated_file.get('webViewLink', 'N/A')}"

    return [TextContent(type="text", text=output)]


async def handle_share_file(service, arguments: dict) -> list[TextContent]:
    """Handle share-file tool."""
    file_id = arguments["fileId"]
    role = arguments["role"]
    perm_type = arguments["type"]
    email = arguments.get("email")

    permission = {
        "type": perm_type,
        "role": role,
    }

    if email:
        permission["emailAddress"] = email

    # Create permission
    service.permissions().create(
        fileId=file_id,
        body=permission,
        fields="id"
    ).execute()

    # Get file info including webViewLink
    file = service.files().get(
        fileId=file_id,
        fields="name, webViewLink"
    ).execute()

    output = f"✅ Shared: {file['name']}\n"
    output += f"Role: {role}\n"
    output += f"Type: {perm_type}\n"
    if email:
        output += f"With: {email}\n"
    output += f"\nShareable link: {file.get('webViewLink', 'N/A')}"

    return [TextContent(type="text", text=output)]


async def handle_search_files(service, arguments: dict) -> list[TextContent]:
    """Handle search-files tool."""
    search_term = arguments["searchTerm"]
    page_size = min(arguments.get("pageSize", 100), 1000)

    # Full-text search query
    query = f"fullText contains '{search_term}'"

    results = service.files().list(
        q=query,
        pageSize=page_size,
        orderBy="modifiedTime desc",
        fields="files(id, name, mimeType, modifiedTime, webViewLink)",
    ).execute()

    files = results.get("files", [])

    if not files:
        return [TextContent(type="text", text=f"No files found matching '{search_term}'.")]

    output = f"Found {len(files)} file(s) matching '{search_term}':\n\n"
    for file in files:
        file_type = "📁" if file.get("mimeType") == "application/vnd.google-apps.folder" else "📄"
        output += f"{file_type} {file['name']}\n"
        output += f"  ID: {file['id']}\n"
        output += f"  Modified: {file.get('modifiedTime', 'unknown')}\n"
        output += f"  Link: {file.get('webViewLink', 'N/A')}\n\n"

    return [TextContent(type="text", text=output)]


async def handle_get_file_metadata(service, arguments: dict) -> list[TextContent]:
    """Handle get-file-metadata tool."""
    file_id = arguments["fileId"]
    fields = arguments.get("fields", "*")

    file = service.files().get(
        fileId=file_id,
        fields=fields
    ).execute()

    # Format as pretty JSON
    output = "File Metadata:\n\n"
    output += json.dumps(file, indent=2)

    return [TextContent(type="text", text=output)]


async def handle_delete_file(service, arguments: dict) -> list[TextContent]:
    """Handle delete-file tool."""
    file_id = arguments["fileId"]

    # Get file name before deleting
    file = service.files().get(
        fileId=file_id,
        fields="name"
    ).execute()

    # Delete (move to trash)
    service.files().delete(fileId=file_id).execute()

    output = f"✅ Deleted: {file['name']}\n"
    output += f"ID: {file_id}\n"
    output += "(File moved to trash)"

    return [TextContent(type="text", text=output)]


async def handle_list_permissions(service, arguments: dict) -> list[TextContent]:
    """Handle list-permissions tool."""
    file_id = arguments["fileId"]

    # Get file name
    file = service.files().get(
        fileId=file_id,
        fields="name"
    ).execute()

    # List permissions
    permissions = service.permissions().list(
        fileId=file_id,
        fields="permissions(id, type, role, emailAddress, displayName)"
    ).execute()

    perms = permissions.get("permissions", [])

    if not perms:
        return [TextContent(type="text", text=f"No permissions found for: {file['name']}")]

    output = f"Permissions for: {file['name']}\n\n"
    for perm in perms:
        output += f"• ID: {perm['id']}\n"
        output += f"  Type: {perm['type']}\n"
        output += f"  Role: {perm['role']}\n"
        if perm.get("emailAddress"):
            output += f"  Email: {perm['emailAddress']}\n"
        if perm.get("displayName"):
            output += f"  Name: {perm['displayName']}\n"
        output += "\n"

    return [TextContent(type="text", text=output)]


async def handle_remove_permission(service, arguments: dict) -> list[TextContent]:
    """Handle remove-permission tool."""
    file_id = arguments["fileId"]
    permission_id = arguments["permissionId"]

    # Get file name
    file = service.files().get(
        fileId=file_id,
        fields="name"
    ).execute()

    # Remove permission
    service.permissions().delete(
        fileId=file_id,
        permissionId=permission_id
    ).execute()

    output = f"✅ Removed permission from: {file['name']}\n"
    output += f"Permission ID: {permission_id}"

    return [TextContent(type="text", text=output)]


async def handle_download_file(service, arguments: dict) -> list[TextContent]:
    """Handle download-file tool."""
    file_id = arguments["fileId"]

    file = service.files().get(
        fileId=file_id,
        fields="name, mimeType, size, webContentLink, webViewLink"
    ).execute()

    output = f"Download Info for: {file['name']}\n\n"
    output += f"Type: {file.get('mimeType', 'unknown')}\n"
    if file.get("size"):
        output += f"Size: {int(file['size']):,} bytes\n"
    output += f"\nView Link: {file.get('webViewLink', 'N/A')}\n"

    if file.get("webContentLink"):
        output += f"Download Link: {file['webContentLink']}\n"
    else:
        output += "Download Link: Not available (Google Docs files need to be exported)\n"

    return [TextContent(type="text", text=output)]


async def handle_upload_file(service, arguments: dict) -> list[TextContent]:
    """Handle upload-file tool."""
    import mimetypes

    file_path = arguments["file_path"]
    name = arguments.get("name")
    parent_id = arguments.get("parent_id")
    mime_type = arguments.get("mime_type")

    # Verify file exists
    if not os.path.exists(file_path):
        return [TextContent(type="text", text=f"Error: File not found at {file_path}")]

    # Get filename if name not provided
    if not name:
        name = os.path.basename(file_path)

    # Auto-detect MIME type if not provided
    if not mime_type:
        mime_type, _ = mimetypes.guess_type(file_path)
        if not mime_type:
            mime_type = "application/octet-stream"

    # Prepare file metadata
    file_metadata = {"name": name}
    if parent_id:
        file_metadata["parents"] = [parent_id]

    # Upload the file
    media = MediaFileUpload(file_path, mimetype=mime_type, resumable=True)

    uploaded_file = service.files().create(
        body=file_metadata,
        media_body=media,
        fields="id, name, mimeType, size, webViewLink, parents"
    ).execute()

    output = f"✅ Uploaded: {uploaded_file['name']}\n"
    output += f"ID: {uploaded_file['id']}\n"
    output += f"Type: {uploaded_file.get('mimeType', 'unknown')}\n"
    if uploaded_file.get('size'):
        output += f"Size: {int(uploaded_file['size']):,} bytes\n"
    if uploaded_file.get('parents'):
        output += f"Parent folder ID: {uploaded_file['parents'][0]}\n"
    output += f"Link: {uploaded_file.get('webViewLink', 'N/A')}"

    return [TextContent(type="text", text=output)]


async def main():
    """Run the Drive MCP server."""
    from mcp.server.stdio import stdio_server

    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
