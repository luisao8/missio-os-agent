# Review Gmail Inbox for Missed Responses

## Purpose
Review Gmail inbox to identify emails from the past X days that require a response but haven't been answered yet.

## When to Use This Skill
Use this skill when the user asks to:
- Check for emails that need responses
- Review missed emails
- Find unanswered messages
- Audit inbox for pending replies
- Check emails from the past X days

## Instructions

### Step 1: Determine Time Range
- Ask the user how many days back to review (default: 7 days if not specified)
- Calculate the date range from today backwards

### Step 2: Access Gmail
- Use available Gmail MCP tools or APIs to access the user's inbox
- Filter emails within the specified date range
- Focus on received emails (not sent emails)

### Step 3: Analyze Each Email
For each email, determine if it needs a response by checking:
- **Does NOT need response if:**
  - It's a newsletter, notification, or automated message
  - It's marked as spam or promotional
  - The user already replied to the thread
  - It's purely informational (receipts, confirmations, updates)
  - It's from a "no-reply" address

- **DOES need response if:**
  - It contains a direct question
  - It requests action, information, or decision from the user
  - It's a personal email expecting engagement
  - It's a meeting request or invitation requiring RSVP
  - It's a follow-up that implies a response is expected
  - The sender is clearly waiting for feedback

### Step 4: Categorize by Priority
Classify emails needing responses:
- **High Priority**: Time-sensitive, from important contacts, explicit requests
- **Medium Priority**: Questions or requests without urgency
- **Low Priority**: Optional responses, casual conversations

### Step 5: Generate Report
Present findings in this format:

```
📧 Gmail Inbox Review - Past [X] Days
Period: [Start Date] to [Today]

SUMMARY
- Total emails reviewed: [N]
- Emails needing response: [N]
  - High priority: [N]
  - Medium priority: [N]
  - Low priority: [N]

HIGH PRIORITY
1. From: [Sender Name/Email]
   Subject: [Subject Line]
   Date: [Date]
   Reason: [Why response needed]
   Preview: [First 2-3 lines of email]

MEDIUM PRIORITY
[Same format as above]

LOW PRIORITY
[Same format as above]

RECOMMENDATIONS
- [Specific actionable suggestions]
```

## Important Notes
- Respect user privacy - only access what's necessary
- If Gmail access is unavailable, inform the user about required permissions or MCP setup
- Be conservative - if unsure whether a response is needed, include it in the report
- Consider the sender's relationship and communication patterns
- Check the entire email thread, not just the latest message

## Error Handling
- If Gmail access fails: Provide clear instructions on how to set up Gmail MCP
- If date range is invalid: Default to 7 days and notify user
- If no emails found: Confirm the search completed successfully

## Example User Queries
- "Check my Gmail for emails I need to respond to"
- "Review my inbox for missed responses in the past 3 days"
- "What emails do I need to reply to?"
- "Scan my Gmail for pending responses"
