# Google Meet MCP Server

Model Context Protocol (MCP) server for Google Meet integration. Enables Claude to create meetings with auto-transcription and retrieve formatted meeting transcripts.

## Features

- **Create Meeting Spaces**: Generate Google Meet links with auto-transcription enabled
- **List Past Meetings**: Search conference records by date range
- **Get Transcripts**: Retrieve formatted, readable meeting transcripts with speaker names and timestamps

## Prerequisites

- Python 3.12+
- Google Cloud Project with Meet API enabled
- OAuth 2.0 credentials (same as used for Calendar/Gmail)

## Installation

1. Create virtual environment:
```bash
cd MCP_servers/meet-mcp
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Enable Google Meet API:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Select your project
   - Navigate to "APIs & Services" > "Library"
   - Search for "Google Meet API"
   - Click "Enable"

4. Add OAuth scopes to your credentials:
   - Ensure your OAuth consent screen includes:
     - `https://www.googleapis.com/auth/meetings.space.created`
     - `https://www.googleapis.com/auth/meetings.space.settings`

## Configuration

The server is configured in `.mcp.json` and uses the same Google credentials as other services.

## Available Tools

### 1. `create-meeting-space`
Creates a new Google Meet space with auto-transcription enabled.

**Parameters**: None

**Returns**: Meeting link, meeting code, and space name

**Example**:
```
User: "Create a meeting"
Claude: [calls create-meeting-space]
Response: "Meeting created successfully. Join at: https://meet.google.com/abc-defg-hij
Meeting Code: abc-defg-hij"
```

### 2. `list-meetings`
Lists past conference records with optional date filtering.

**Parameters**:
- `start_date` (optional): Start date in YYYY-MM-DD format
- `end_date` (optional): End date in YYYY-MM-DD format
- `limit` (optional): Maximum results (default 25, max 100)

**Returns**: Array of conference records with IDs, codes, and timestamps

**Example**:
```
User: "Show me meetings from last week"
Claude: [calls list-meetings with start_date="2024-01-08", end_date="2024-01-15"]
Response: [
  {
    "conference_id": "conferenceRecords/abc123",
    "meeting_code": "abc-defg-hij",
    "start_time": "2024-01-10T14:00:00Z",
    "end_time": "2024-01-10T15:30:00Z",
    "duration_minutes": 90
  }
]
```

### 3. `get-meeting-transcript`
Retrieves formatted transcript for a specific meeting.

**Parameters**:
- `conference_id` (required): Conference record ID from list-meetings

**Returns**: Formatted transcript with speaker names, timestamps, and full conversation

**Example**:
```
User: "Get the transcript from that meeting"
Claude: [calls get-meeting-transcript with conference_id="conferenceRecords/abc123"]
Response:
================================================================================
MEETING TRANSCRIPT
================================================================================
Conference ID: conferenceRecords/abc123
Date: 2024-01-10 14:00:00 UTC
--------------------------------------------------------------------------------

[14:00:15] John Smith:
  Hello everyone, let's start the meeting

[14:00:20] Sarah Lee:
  Thanks for joining, I have the slides ready
...
```

## Usage with Claude

Once configured, Claude can:

1. **Create meetings**: "Create a meeting for tomorrow's sync"
2. **Find past meetings**: "Show me meetings from yesterday"
3. **Get transcripts**: "Get the transcript from the 2pm meeting"

## Authentication

First run will open a browser for OAuth authentication. Token is saved to `token.json` for subsequent use.

## Notes

- Transcripts are only available for meetings where transcription was enabled
- Transcript entries are retained for 30 days after conference ends
- Participant names are resolved from conference participant data
- Meetings must be completed before transcripts are available

## Troubleshooting

**"No transcripts found"**: Ensure auto-transcription was enabled when the space was created

**Authentication errors**: Delete `token.json` and re-authenticate

**API not enabled**: Enable Google Meet API in Cloud Console

**Missing scopes**: Update OAuth consent screen to include required scopes
