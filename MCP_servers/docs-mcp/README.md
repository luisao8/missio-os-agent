# Google Docs MCP Server

MCP server for simple Google Docs operations - create documents and work with plain text.

## Features

### 6 Simple Tools (Plain Text Only):

1. **create-document** - Create new Google Docs with optional initial text
2. **add-text** - Insert text at specific position (index-based)
3. **read-document** - Read full text content
4. **append-text** - Add text to the end
5. **replace-text** - Find and replace text
6. **get-document-info** - Get title, link, size, timestamps

**Note**: This is intentionally simple - plain text only. No formatting, images, tables, or links.

## Setup

### 1. Install Dependencies

```bash
cd MCP_servers/docs-mcp
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure OAuth

Uses shared Google credentials from `MCP_servers/google-credentials/`:
- `credentials.json` - OAuth 2.0 client credentials
- `token-docs.json` - Will be created on first use

### 3. Enable Google Docs API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select project: **missio-final-os**
3. Enable **Google Docs API**

### 4. Add to .mcp.json

```json
{
  "mcpServers": {
    "docs": {
      "command": "/Users/luisalarcon/Documents/Pruebas/Claude Code/general_assistant/MCP_servers/docs-mcp/venv/bin/python",
      "args": ["-m", "docs"],
      "env": {
        "PYTHONPATH": "/Users/luisalarcon/Documents/Pruebas/Claude Code/general_assistant/MCP_servers/docs-mcp/src",
        "GOOGLE_CREDENTIALS_PATH": "/Users/luisalarcon/Documents/Pruebas/Claude Code/general_assistant/MCP_servers/google-credentials/credentials.json"
      }
    }
  }
}
```

## Usage Examples

### Create Document
```
Create a new document titled "Meeting Notes" with initial text "Attendees:\n\n"
```

### Append Text
```
Append "Action Items:\n- Follow up on Q1 budget" to document ID abc123
```

### Read Document
```
Read the full content of document ID abc123
```

### Replace Text
```
In document ID abc123, replace "TODO" with "DONE"
```

### Insert Text
```
Insert "Important: " at index 1 (start) of document ID abc123
```

## Index-Based Positioning

- Index 1 = start of document
- Use `read-document` to see current content and plan insertions
- `append-text` automatically finds the end

## What's NOT Included

This server intentionally keeps things simple. It does NOT support:
- Text formatting (bold, italic, font, color, etc.)
- Images or drawings
- Tables
- Links or bookmarks
- Headers and footers
- Comments or suggestions

For these features, use the Google Docs web interface.

## OAuth Scopes

- `https://www.googleapis.com/auth/documents` - Full Docs access
- `https://www.googleapis.com/auth/drive.file` - Access to docs created by this app

## Technical Details

- **Pattern**: Low-level MCP Server (following gmail-mcp)
- **Python**: 3.12+
- **Transport**: stdio
- **Authentication**: OAuth 2.0 with refresh tokens
