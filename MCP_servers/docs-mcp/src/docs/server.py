"""Google Docs MCP Server.

This server provides simple text-based tools for Google Docs.
Plain text only - no formatting, images, tables, or links.
"""

import asyncio
import logging
import os
from pathlib import Path
from typing import Any

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from mcp.server import Server
from mcp.types import Tool, TextContent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# OAuth 2.0 scopes for Google Docs
SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/drive.file",
]

# Initialize MCP server
server = Server("docs")


def get_docs_service():
    """Authenticate and return Google Docs service."""
    creds = None
    credentials_path = os.environ.get("GOOGLE_CREDENTIALS_PATH")

    if not credentials_path:
        raise ValueError("GOOGLE_CREDENTIALS_PATH environment variable not set")

    credentials_dir = Path(credentials_path).parent
    token_path = credentials_dir / "token-docs.json"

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

    return build("docs", "v1", credentials=creds)


def get_drive_service():
    """Authenticate and return Google Drive service for file operations."""
    creds = None
    credentials_path = os.environ.get("GOOGLE_CREDENTIALS_PATH")

    if not credentials_path:
        raise ValueError("GOOGLE_CREDENTIALS_PATH environment variable not set")

    credentials_dir = Path(credentials_path).parent
    token_path = credentials_dir / "token-docs.json"

    # Use same token as docs
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

    return build("drive", "v3", credentials=creds)


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available Docs tools."""
    return [
        Tool(
            name="create-document",
            description="Create a new Google Doc with optional title and initial text",
            inputSchema={
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Title of the document",
                    },
                    "initialText": {
                        "type": "string",
                        "description": "Initial text content (optional)",
                    },
                },
                "required": ["title"],
            },
        ),
        Tool(
            name="add-text",
            description="Insert text at a specific position in the document (index-based)",
            inputSchema={
                "type": "object",
                "properties": {
                    "documentId": {
                        "type": "string",
                        "description": "ID of the document",
                    },
                    "text": {
                        "type": "string",
                        "description": "Text to insert",
                    },
                    "index": {
                        "type": "number",
                        "description": "Character index where to insert (1 = start of document)",
                    },
                },
                "required": ["documentId", "text", "index"],
            },
        ),
        Tool(
            name="read-document",
            description="Read the full text content of a document",
            inputSchema={
                "type": "object",
                "properties": {
                    "documentId": {
                        "type": "string",
                        "description": "ID of the document",
                    },
                },
                "required": ["documentId"],
            },
        ),
        Tool(
            name="append-text",
            description="Add text to the end of the document",
            inputSchema={
                "type": "object",
                "properties": {
                    "documentId": {
                        "type": "string",
                        "description": "ID of the document",
                    },
                    "text": {
                        "type": "string",
                        "description": "Text to append",
                    },
                },
                "required": ["documentId", "text"],
            },
        ),
        Tool(
            name="replace-text",
            description="Replace all occurrences of text in the document",
            inputSchema={
                "type": "object",
                "properties": {
                    "documentId": {
                        "type": "string",
                        "description": "ID of the document",
                    },
                    "findText": {
                        "type": "string",
                        "description": "Text to find",
                    },
                    "replaceText": {
                        "type": "string",
                        "description": "Text to replace with",
                    },
                },
                "required": ["documentId", "findText", "replaceText"],
            },
        ),
        Tool(
            name="get-document-info",
            description="Get basic information about a document (title, link, size)",
            inputSchema={
                "type": "object",
                "properties": {
                    "documentId": {
                        "type": "string",
                        "description": "ID of the document",
                    },
                },
                "required": ["documentId"],
            },
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls for Docs operations."""
    try:
        docs_service = get_docs_service()

        if name == "create-document":
            return await handle_create_document(docs_service, arguments)
        elif name == "add-text":
            return await handle_add_text(docs_service, arguments)
        elif name == "read-document":
            return await handle_read_document(docs_service, arguments)
        elif name == "append-text":
            return await handle_append_text(docs_service, arguments)
        elif name == "replace-text":
            return await handle_replace_text(docs_service, arguments)
        elif name == "get-document-info":
            return await handle_get_document_info(docs_service, arguments)
        else:
            raise ValueError(f"Unknown tool: {name}")

    except HttpError as error:
        logger.error(f"Docs API error: {error}")
        return [TextContent(type="text", text=f"Error: {error}")]
    except Exception as error:
        logger.error(f"Unexpected error: {error}")
        return [TextContent(type="text", text=f"Error: {error}")]


async def handle_create_document(service, arguments: dict) -> list[TextContent]:
    """Handle create-document tool."""
    title = arguments["title"]
    initial_text = arguments.get("initialText")

    # Create document
    document = service.documents().create(
        body={"title": title}
    ).execute()

    doc_id = document["documentId"]
    doc_title = document["title"]

    # Add initial text if provided
    if initial_text:
        requests = [
            {
                "insertText": {
                    "location": {"index": 1},
                    "text": initial_text,
                }
            }
        ]
        service.documents().batchUpdate(
            documentId=doc_id,
            body={"requests": requests}
        ).execute()

    # Get Drive link
    drive_service = get_drive_service()
    file = drive_service.files().get(
        fileId=doc_id,
        fields="webViewLink"
    ).execute()

    output = f"✅ Created document: {doc_title}\n"
    output += f"ID: {doc_id}\n"
    output += f"Link: {file.get('webViewLink', 'N/A')}"

    if initial_text:
        output += f"\n\nInitial text added ({len(initial_text)} characters)"

    return [TextContent(type="text", text=output)]


async def handle_add_text(service, arguments: dict) -> list[TextContent]:
    """Handle add-text tool."""
    doc_id = arguments["documentId"]
    text = arguments["text"]
    index = arguments["index"]

    # Insert text at index
    requests = [
        {
            "insertText": {
                "location": {"index": index},
                "text": text,
            }
        }
    ]

    service.documents().batchUpdate(
        documentId=doc_id,
        body={"requests": requests}
    ).execute()

    output = f"✅ Inserted text at index {index}\n"
    output += f"Characters added: {len(text)}\n"
    output += f"Document ID: {doc_id}"

    return [TextContent(type="text", text=output)]


async def handle_read_document(service, arguments: dict) -> list[TextContent]:
    """Handle read-document tool."""
    doc_id = arguments["documentId"]

    # Get document
    document = service.documents().get(documentId=doc_id).execute()

    # Extract text from document
    content = document.get("body", {}).get("content", [])
    text_parts = []

    for element in content:
        if "paragraph" in element:
            paragraph = element["paragraph"]
            for text_run in paragraph.get("elements", []):
                if "textRun" in text_run:
                    text_parts.append(text_run["textRun"]["content"])

    full_text = "".join(text_parts)

    output = f"Document: {document.get('title', 'Untitled')}\n"
    output += f"ID: {doc_id}\n"
    output += f"Length: {len(full_text)} characters\n\n"
    output += "--- CONTENT ---\n"
    output += full_text

    return [TextContent(type="text", text=output)]


async def handle_append_text(service, arguments: dict) -> list[TextContent]:
    """Handle append-text tool."""
    doc_id = arguments["documentId"]
    text = arguments["text"]

    # Get document to find end index
    document = service.documents().get(documentId=doc_id).execute()

    # Find end of document (last index)
    content = document.get("body", {}).get("content", [])
    end_index = 1

    if content:
        last_element = content[-1]
        end_index = last_element.get("endIndex", 1)

    # Insert text at end
    requests = [
        {
            "insertText": {
                "location": {"index": end_index - 1},
                "text": text,
            }
        }
    ]

    service.documents().batchUpdate(
        documentId=doc_id,
        body={"requests": requests}
    ).execute()

    output = f"✅ Appended text to document\n"
    output += f"Characters added: {len(text)}\n"
    output += f"Document ID: {doc_id}"

    return [TextContent(type="text", text=output)]


async def handle_replace_text(service, arguments: dict) -> list[TextContent]:
    """Handle replace-text tool."""
    doc_id = arguments["documentId"]
    find_text = arguments["findText"]
    replace_text = arguments["replaceText"]

    # Replace all occurrences
    requests = [
        {
            "replaceAllText": {
                "containsText": {
                    "text": find_text,
                    "matchCase": False,
                },
                "replaceText": replace_text,
            }
        }
    ]

    result = service.documents().batchUpdate(
        documentId=doc_id,
        body={"requests": requests}
    ).execute()

    # Count replacements
    occurrences = 0
    for reply in result.get("replies", []):
        if "replaceAllText" in reply:
            occurrences = reply["replaceAllText"].get("occurrencesChanged", 0)

    output = f"✅ Replaced text in document\n"
    output += f"Find: '{find_text}'\n"
    output += f"Replace: '{replace_text}'\n"
    output += f"Occurrences changed: {occurrences}\n"
    output += f"Document ID: {doc_id}"

    return [TextContent(type="text", text=output)]


async def handle_get_document_info(service, arguments: dict) -> list[TextContent]:
    """Handle get-document-info tool."""
    doc_id = arguments["documentId"]

    # Get document
    document = service.documents().get(documentId=doc_id).execute()

    # Extract text to count characters
    content = document.get("body", {}).get("content", [])
    char_count = 0

    for element in content:
        if "paragraph" in element:
            paragraph = element["paragraph"]
            for text_run in paragraph.get("elements", []):
                if "textRun" in text_run:
                    char_count += len(text_run["textRun"]["content"])

    # Get Drive link
    drive_service = get_drive_service()
    file = drive_service.files().get(
        fileId=doc_id,
        fields="webViewLink, modifiedTime, createdTime"
    ).execute()

    output = f"Document Info:\n\n"
    output += f"Title: {document.get('title', 'Untitled')}\n"
    output += f"ID: {doc_id}\n"
    output += f"Characters: {char_count:,}\n"
    output += f"Created: {file.get('createdTime', 'Unknown')}\n"
    output += f"Modified: {file.get('modifiedTime', 'Unknown')}\n"
    output += f"Link: {file.get('webViewLink', 'N/A')}"

    return [TextContent(type="text", text=output)]


async def main():
    """Run the Docs MCP server."""
    from mcp.server.stdio import stdio_server

    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
