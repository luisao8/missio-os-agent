# Google Drive MCP Server

MCP server for Google Drive operations - list, create, move, share, search, and manage files and folders.

## Features

### 10 Tools Available:

1. **list-files** - List files and folders with filtering
2. **create-folder** - Create new folders
3. **move-file** - Move files/folders between locations
4. **share-file** - Share with permissions (returns shareable link)
5. **search-files** - Full-text search across Drive
6. **get-file-metadata** - Get detailed file information
7. **delete-file** - Delete files/folders (move to trash)
8. **list-permissions** - View who has access
9. **remove-permission** - Revoke access
10. **download-file** - Get download links

## Setup

### 1. Install Dependencies

```bash
cd MCP_servers/drive-mcp
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure OAuth

Uses shared Google credentials from `MCP_servers/google-credentials/`:
- `credentials.json` - OAuth 2.0 client credentials
- `token-drive.json` - Will be created on first use

### 3. Enable Google Drive API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Select project: **missio-final-os**
3. Enable **Google Drive API**

### 4. Add to .mcp.json

```json
{
  "mcpServers": {
    "drive": {
      "command": "/Users/luisalarcon/Documents/Pruebas/Claude Code/general_assistant/MCP_servers/drive-mcp/venv/bin/python",
      "args": ["-m", "drive"],
      "env": {
        "PYTHONPATH": "/Users/luisalarcon/Documents/Pruebas/Claude Code/general_assistant/MCP_servers/drive-mcp/src",
        "GOOGLE_CREDENTIALS_PATH": "/Users/luisalarcon/Documents/Pruebas/Claude Code/general_assistant/MCP_servers/google-credentials/credentials.json"
      }
    }
  }
}
```

## Usage Examples

### List Files
```
List all PDF files modified in the last week
```

### Create Folder
```
Create a folder named "Q1 Reports" in My Drive
```

### Share File
```
Share file ID abc123 with john@example.com as a writer
```

### Share with Link
```
Share file ID abc123 with anyone who has the link (role: reader)
```

### Search
```
Search for files containing "budget 2024"
```

### Move File
```
Move file ID abc123 to folder ID xyz789
```

## OAuth Scopes

- `https://www.googleapis.com/auth/drive` - Full Drive access
- `https://www.googleapis.com/auth/drive.file` - Files created by this app
- `https://www.googleapis.com/auth/drive.metadata` - File metadata

## Technical Details

- **Pattern**: Low-level MCP Server (following gmail-mcp)
- **Python**: 3.12+
- **Transport**: stdio
- **Authentication**: OAuth 2.0 with refresh tokens
