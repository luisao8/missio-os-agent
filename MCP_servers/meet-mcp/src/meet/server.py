#!/usr/bin/env python3

from typing import Any, Optional, List, Dict
import argparse
import os
import asyncio
import logging
from datetime import datetime, timezone

from mcp.server.models import InitializationOptions
import mcp.types as types
from mcp.server import NotificationOptions, Server
import mcp.server.stdio

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MeetService:
    SCOPES = [
        'https://www.googleapis.com/auth/meetings.space.created',
        'https://www.googleapis.com/auth/meetings.space.settings'
    ]

    def __init__(self, creds_file_path: str, token_path: str):
        logger.info(f"Initializing MeetService with creds file: {creds_file_path}")
        self.creds_file_path = creds_file_path
        self.token_path = token_path
        self.token = self._get_token()
        logger.info("Token retrieved successfully")
        self.service = self._get_service()
        logger.info("Google Meet service initialized")

    def _get_token(self) -> Credentials:
        """Get or refresh Google API token"""
        token = None

        if os.path.exists(self.token_path):
            logger.info('Loading token from file')
            token = Credentials.from_authorized_user_file(self.token_path, self.SCOPES)

        if not token or not token.valid:
            if token and token.expired and token.refresh_token:
                logger.info('Refreshing token')
                token.refresh(Request())
            else:
                logger.info('Fetching new token')
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.creds_file_path, self.SCOPES)
                token = flow.run_local_server(
                    port=0,
                    prompt='select_account',
                    authorization_prompt_message='Login with luis.alarcon@missioia.com',
                    success_message='Authentication successful! You can close this window.'
                )

            with open(self.token_path, 'w') as token_file:
                token_file.write(token.to_json())
                logger.info(f'Token saved to {self.token_path}')

        return token

    def _get_service(self) -> Any:
        """Initialize Google Meet API service"""
        try:
            service = build('meet', 'v2', credentials=self.token)
            return service
        except HttpError as error:
            logger.error(f'An error occurred building Meet service: {error}')
            raise ValueError(f'An error occurred: {error}')

    async def create_meeting_space(self) -> Dict[str, str]:
        """
        Creates a Google Meet space with auto-transcription enabled.

        Returns:
            Dictionary with meetingUri, meetingCode, and spaceName
        """
        try:
            space_body = {
                'config': {
                    'artifactConfig': {
                        'transcriptionConfig': {
                            'autoTranscriptionGeneration': 'ON'
                        }
                    }
                }
            }

            space = await asyncio.to_thread(
                self.service.spaces().create(body=space_body).execute
            )

            logger.info(f"Meeting space created: {space.get('name')}")

            return {
                'status': 'success',
                'meeting_uri': space.get('meetingUri', ''),
                'meeting_code': space.get('meetingCode', ''),
                'space_name': space.get('name', ''),
                'message': f"Meeting created successfully. Join at: {space.get('meetingUri', '')}"
            }
        except HttpError as error:
            logger.error(f"Error creating meeting space: {error}")
            return {
                'status': 'error',
                'error_message': str(error)
            }

    async def list_meetings(self,
                           start_date: Optional[str] = None,
                           end_date: Optional[str] = None,
                           limit: int = 25) -> List[Dict[str, Any]]:
        """
        Lists past conference records with optional date filtering.

        Args:
            start_date: Start date in ISO format (YYYY-MM-DD)
            end_date: End date in ISO format (YYYY-MM-DD)
            limit: Maximum number of results (default 25, max 100)

        Returns:
            List of conference records with basic info
        """
        try:
            # Build filter query
            filters = []
            if start_date:
                start_datetime = f"{start_date}T00:00:00.000Z"
                filters.append(f'start_time>="{start_datetime}"')
            if end_date:
                end_datetime = f"{end_date}T23:59:59.999Z"
                filters.append(f'start_time<="{end_datetime}"')

            filter_query = ' AND '.join(filters) if filters else None

            # Ensure limit is within bounds
            page_size = min(limit, 100)

            # Call API
            request_params = {'pageSize': page_size}
            if filter_query:
                request_params['filter'] = filter_query

            response = await asyncio.to_thread(
                self.service.conferenceRecords().list(**request_params).execute
            )

            conference_records = response.get('conferenceRecords', [])

            # Format results
            meetings = []
            for record in conference_records:
                start_time = record.get('startTime', '')
                end_time = record.get('endTime', '')

                # Calculate duration if both times available
                duration_minutes = None
                if start_time and end_time:
                    try:
                        start_dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
                        end_dt = datetime.fromisoformat(end_time.replace('Z', '+00:00'))
                        duration_minutes = int((end_dt - start_dt).total_seconds() / 60)
                    except:
                        pass

                # Extract meeting code from space name
                space_name = record.get('space', '')
                meeting_code = space_name.split('/')[-1] if space_name else ''

                meetings.append({
                    'conference_id': record.get('name', ''),
                    'meeting_code': meeting_code,
                    'space': space_name,
                    'start_time': start_time,
                    'end_time': end_time or 'Ongoing',
                    'duration_minutes': duration_minutes
                })

            logger.info(f"Found {len(meetings)} conference records")
            return meetings

        except HttpError as error:
            logger.error(f"Error listing meetings: {error}")
            return [{'error': str(error)}]

    async def get_meeting_transcript(self, conference_id: str) -> str:
        """
        Gets formatted, readable transcript for a meeting.

        Args:
            conference_id: Conference record ID (format: conferenceRecords/{id})

        Returns:
            Formatted transcript string ready for display
        """
        try:
            # Step 1: List transcripts for this conference
            transcripts_response = await asyncio.to_thread(
                self.service.conferenceRecords().transcripts().list(
                    parent=conference_id
                ).execute
            )

            transcripts = transcripts_response.get('transcripts', [])

            if not transcripts:
                return "No transcripts found for this meeting. Transcription may not have been enabled or the meeting may not have been recorded."

            # Use the first transcript
            transcript = transcripts[0]
            transcript_name = transcript.get('name', '')

            logger.info(f"Found transcript: {transcript_name}")

            # Step 2: Get all transcript entries (handle pagination)
            all_entries = []
            page_token = None

            while True:
                params = {
                    'parent': transcript_name,
                    'pageSize': 100  # Max allowed
                }
                if page_token:
                    params['pageToken'] = page_token

                entries_response = await asyncio.to_thread(
                    self.service.conferenceRecords().transcripts().entries().list(
                        **params
                    ).execute
                )

                entries = entries_response.get('transcriptEntries', [])
                all_entries.extend(entries)

                page_token = entries_response.get('nextPageToken')
                if not page_token:
                    break

            if not all_entries:
                return "Transcript exists but no entries found. The transcript may still be processing."

            logger.info(f"Retrieved {len(all_entries)} transcript entries")

            # Step 3: Get participant names
            participant_ids = set()
            for entry in all_entries:
                if 'participant' in entry:
                    participant_ids.add(entry['participant'])

            participant_names = await self._get_participant_names(
                conference_id, list(participant_ids)
            )

            # Step 4: Format the transcript
            formatted_transcript = await self._format_transcript(
                all_entries, participant_names, transcript, conference_id
            )

            return formatted_transcript

        except HttpError as error:
            logger.error(f"Error getting transcript: {error}")
            return f"Error retrieving transcript: {str(error)}"

    async def _get_participant_names(self,
                                     conference_id: str,
                                     participant_ids: List[str]) -> Dict[str, str]:
        """
        Gets participant names for given IDs.

        Args:
            conference_id: Conference record ID
            participant_ids: List of participant resource names

        Returns:
            Dictionary mapping participant ID to display name
        """
        participant_map = {}

        for participant_id in participant_ids:
            try:
                participant = await asyncio.to_thread(
                    self.service.conferenceRecords().participants().get(
                        name=participant_id
                    ).execute
                )

                # Try to get the most readable name
                name = (
                    participant.get('signedinUser', {}).get('displayName') or
                    participant.get('phoneUser', {}).get('displayName') or
                    participant.get('anonymousUser', {}).get('displayName') or
                    'Unknown Participant'
                )

                participant_map[participant_id] = name

            except HttpError as error:
                logger.warning(f"Could not fetch participant {participant_id}: {error}")
                participant_map[participant_id] = 'Unknown Participant'

        return participant_map

    async def _format_transcript(self,
                                 entries: List[Dict],
                                 participant_names: Dict[str, str],
                                 transcript_info: Dict,
                                 conference_id: str) -> str:
        """
        Formats transcript entries into readable conversation format.

        Args:
            entries: List of transcript entry objects
            participant_names: Map of participant ID to name
            transcript_info: Transcript metadata
            conference_id: Conference record ID

        Returns:
            Formatted transcript string
        """
        lines = []

        # Header
        lines.append("=" * 80)
        lines.append("MEETING TRANSCRIPT")
        lines.append("=" * 80)
        lines.append(f"Conference ID: {conference_id}")
        lines.append(f"Transcript: {transcript_info.get('name', 'N/A')}")

        start_time = transcript_info.get('startTime', '')
        if start_time:
            try:
                dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
                lines.append(f"Date: {dt.strftime('%Y-%m-%d %H:%M:%S UTC')}")
            except:
                lines.append(f"Date: {start_time}")

        lines.append("-" * 80)
        lines.append("")

        # Transcript entries
        for entry in entries:
            # Parse time
            start_time = entry.get('startTime', '')
            try:
                dt = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
                time_str = dt.strftime('%H:%M:%S')
            except:
                time_str = start_time[:8] if len(start_time) >= 8 else 'N/A'

            # Get participant name
            participant_id = entry.get('participant', '')
            participant_name = participant_names.get(participant_id, 'Unknown')

            # Get text
            text = entry.get('text', '').strip()

            # Format entry
            lines.append(f"[{time_str}] {participant_name}:")
            lines.append(f"  {text}")
            lines.append("")

        lines.append("=" * 80)
        lines.append(f"Total entries: {len(entries)}")
        lines.append("=" * 80)

        return '\n'.join(lines)


async def main(creds_file_path: str, token_path: str):

    meet_service = MeetService(creds_file_path, token_path)
    server = Server("google-meet")

    @server.list_tools()
    async def handle_list_tools() -> list[types.Tool]:
        return [
            types.Tool(
                name="create-meeting-space",
                description="Creates a Google Meet space with auto-transcription enabled. Returns meeting link and code.",
                inputSchema={
                    "type": "object",
                    "properties": {},
                    "required": []
                },
            ),
            types.Tool(
                name="list-meetings",
                description="Lists past meetings with optional date filtering. Returns conference IDs, meeting codes, and timestamps.",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "start_date": {
                            "type": "string",
                            "description": "Start date in YYYY-MM-DD format (optional)"
                        },
                        "end_date": {
                            "type": "string",
                            "description": "End date in YYYY-MM-DD format (optional)"
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum number of results (default 25, max 100)"
                        }
                    },
                    "required": []
                },
            ),
            types.Tool(
                name="get-meeting-transcript",
                description="Gets formatted, readable transcript for a specific meeting. Returns full conversation with timestamps and speaker names.",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "conference_id": {
                            "type": "string",
                            "description": "Conference record ID (format: conferenceRecords/{id})"
                        }
                    },
                    "required": ["conference_id"]
                },
            ),
        ]

    @server.call_tool()
    async def handle_call_tool(
        name: str, arguments: dict | None
    ) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:

        if name == "create-meeting-space":
            result = await meet_service.create_meeting_space()

            if result.get('status') == 'success':
                response_text = result.get('message', 'Meeting created')
                response_text += f"\n\nMeeting Code: {result.get('meeting_code')}"
                response_text += f"\nSpace Name: {result.get('space_name')}"
            else:
                response_text = f"Error: {result.get('error_message')}"

            return [types.TextContent(type="text", text=response_text)]

        elif name == "list-meetings":
            start_date = arguments.get('start_date') if arguments else None
            end_date = arguments.get('end_date') if arguments else None
            limit = arguments.get('limit', 25) if arguments else 25

            meetings = await meet_service.list_meetings(start_date, end_date, limit)

            return [types.TextContent(
                type="text",
                text=str(meetings),
                artifact={"type": "json", "data": meetings}
            )]

        elif name == "get-meeting-transcript":
            if not arguments or 'conference_id' not in arguments:
                raise ValueError("Missing required parameter: conference_id")

            conference_id = arguments['conference_id']
            transcript = await meet_service.get_meeting_transcript(conference_id)

            return [types.TextContent(type="text", text=transcript)]

        else:
            logger.error(f"Unknown tool: {name}")
            raise ValueError(f"Unknown tool: {name}")

    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="google-meet",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Google Meet MCP Server')
    parser.add_argument('--creds-file-path',
                        required=True,
                        help='OAuth 2.0 credentials file path')
    parser.add_argument('--token-path',
                        required=True,
                        help='File location to store and retrieve access and refresh tokens')

    args = parser.parse_args()
    asyncio.run(main(args.creds_file_path, args.token_path))
