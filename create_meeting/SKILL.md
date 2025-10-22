# Create Meeting

## Purpose
Create calendar meetings with contacts, automatically gathering attendee information from Gmail if not provided, and generating meeting details including online meeting links and agenda descriptions.

## When to Use This Skill
Use this skill when the user asks to:
- Schedule a meeting
- Create a calendar event with specific people
- Set up a call or video meeting
- Arrange a discussion or sync
- Book time with contacts

## Instructions

### Step 1: Gather Meeting Requirements
Ask the user for (if not already provided):
- Meeting title/subject
- Date and time
- Duration (default: 30 minutes if not specified)
- Meeting context or topic to discuss
- Attendee emails (if user provides them, skip Step 2)

### Step 2: Find Attendees (if emails not provided)
If the user hasn't provided attendee emails:
1. Ask user to clarify who the meeting is with (name, company, or context)
2. Search Gmail for recent emails with that person/context
3. Extract email addresses from the search results
4. Present found contacts to user for confirmation:
   ```
   Found these contacts:
   - [Name] <email@example.com> (last contacted: [date])
   - [Name] <email@example.com> (last contacted: [date])

   Should I invite all of these? Or select specific ones?
   ```
5. Wait for user confirmation before proceeding

### Step 3: Generate Meeting Description
Based on the meeting context provided by the user:
- Create a concise agenda with bullet points
- Include any relevant background from Gmail threads (if applicable)
- Add key discussion points
- Format clearly:
  ```
  Agenda:
  • [Topic 1]
  • [Topic 2]
  • [Topic 3]

  Background:
  [Brief context if available]

  Expected outcomes:
  [What should be decided/accomplished]
  ```

### Step 4: Generate Online Meeting Link
- Use available calendar API to create an online meeting link (Google Meet, Zoom, etc.)
- If calendar API doesn't support meeting links, note that user should add manually
- Default to Google Meet for Google Calendar integrations

### Step 5: Create Calendar Event
Using available Calendar MCP or API:
1. Create event with:
   - Title
   - Date and time
   - Duration
   - Attendees (email addresses)
   - Description (from Step 3)
   - Online meeting link (from Step 4)
   - Location: "Online" or the meeting link
2. Send calendar invitations to all attendees
3. Confirm creation to user

### Step 6: Provide Confirmation
Present summary:
```
✅ Meeting Created Successfully

Title: [Meeting Title]
Date: [Day, Date]
Time: [Start Time] - [End Time] ([Duration])
Attendees: [List of email addresses]
Meeting Link: [URL]

Calendar invitations have been sent to all attendees.

Next steps:
- [Any relevant action items]
```

## Important Notes
- Always confirm attendees before sending invitations
- If Gmail search returns multiple possible contacts, ask user to clarify
- Default to 30-minute meetings unless specified
- Use user's timezone (check calendar settings or ask)
- If no calendar access available, provide meeting details for manual entry
- Be respectful of privacy - only search relevant email threads

## Error Handling
- **No calendar access**: Provide formatted meeting details for manual creation
- **Contact not found in Gmail**: Ask user to provide email address directly
- **Multiple matches for contact**: Present all options and ask user to choose
- **Calendar API fails**: Provide all meeting details and suggest manual creation
- **No meeting link available**: Note in description that user should add meeting link manually

## Example User Queries
- "Schedule a meeting with John from Acme Corp next Tuesday at 2pm"
- "Create a 1-hour sync with the design team tomorrow"
- "Set up a call with Sarah to discuss the Q4 proposal"
- "Book a meeting with the people I emailed about the project yesterday"
- "Schedule a meeting with john.doe@company.com and jane.smith@company.com for Friday at 10am to review the budget"

## Advanced Features
- If user references "the email thread" or "that conversation", search Gmail for recent relevant thread and:
  - Extract context for meeting description
  - Identify all participants for attendee list
  - Reference specific discussion points in agenda

## Privacy & Security
- Only access Gmail and Calendar with explicit user permission
- Don't store email content longer than necessary
- Confirm before sending invitations to prevent accidental invites
