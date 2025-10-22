---
name: Review Gmail Inbox for Missed Facturas
description: Automate the review of Gmail inbox for missed facturas (invoices), send acknowledgment responses, and upload to Google Drive
---

# Review Gmail Inbox for Missed Facturas

This skill enables Claude to automatically review your Gmail inbox for missed facturas (invoices), respond to them, and organize them in Google Drive.

## Overview

When invoked, this skill will:
1. Search Gmail for emails containing facturas from the past X days (user-specified)
2. Identify emails that haven't received a response
3. Send an automated acknowledgment reply using Gmail MCP
4. Extract the factura attachments from the email
5. Upload the factura to the appropriate folder in Google Drive

## Prerequisites

- Gmail MCP server must be configured and available
- Google Drive MCP server must be configured and available
- User must specify the number of days to look back
- User should specify the Drive folder structure/naming convention

## Workflow Instructions

### Step 1: Search for Factura Emails

Use the Gmail MCP to search for emails containing facturas:
- Search query should include terms like: "factura", "invoice", "recibo", "receipt"
- Filter by date range based on user-specified days (e.g., "newer_than:7d")
- Look for emails with attachments (has:attachment)
- Suggested query format: `"factura OR invoice has:attachment newer_than:{days}d"`

### Step 2: Identify Emails Without Responses

For each email found:
- Check if there's a reply in the thread using Gmail MCP
- Look for emails where the thread count is 1 (no replies)
- Create a list of emails that need responses

### Step 3: Send Acknowledgment Response

For each email without a response:
- Compose a professional acknowledgment message in Spanish (or user's preferred language)
- Standard message template:
  ```
  Estimado/a [Sender],

  Confirmamos la recepción de su factura.
  Hemos recibido el documento correctamente y procederemos con su procesamiento.

  Gracias por su atención.

  Saludos cordiales
  ```
- Use Gmail MCP to send the reply
- Mark the email as processed

### Step 4: Extract Factura Attachments

For each email:
- Identify PDF or image attachments (common factura formats: PDF, PNG, JPG)
- Download the attachment using Gmail MCP
- Note the attachment filename and email metadata (date, sender, subject)

### Step 5: Upload to Google Drive

Using Drive MCP:
- Determine the appropriate folder based on:
  - Date (e.g., folder structure: YYYY/MM/)
  - Sender/company name
  - Invoice type
  - User's specified folder convention
- Upload the factura to the correct Drive folder
- Use a clear naming convention: `YYYY-MM-DD_CompanyName_Factura.pdf`
- Confirm successful upload

## Parameters to Request from User

Before executing, ask the user:
1. **Days to look back**: How many days should be reviewed? (default: 7)
2. **Drive folder structure**: What's the folder organization in Drive?
   - Example: "2025/Facturas/[Month]/"
   - Example: "Facturas/[Company Name]/"
3. **Search terms**: Any specific keywords to include/exclude?
4. **Language preference**: Language for the acknowledgment response (default: Spanish)

## Error Handling

- If Gmail MCP is not available, inform the user to configure it
- If Drive MCP is not available, inform the user to configure it
- If no facturas are found, report this to the user
- If upload fails, log the error and continue with remaining facturas
- If a factura has no attachment, skip and log

## Best Practices

- Always confirm with the user before sending bulk responses
- Provide a summary of actions taken (emails responded to, facturas uploaded)
- Log any errors or skipped emails
- Ask for confirmation if ambiguous folder structures are detected
- Respect email rate limits when sending bulk responses

## Example Usage

User: "Check my inbox for missed facturas from the last 10 days and process them"

Claude should:
1. Ask about Drive folder structure if not previously specified
2. Search Gmail for facturas from the last 10 days
3. List the facturas found and ask for confirmation
4. Send acknowledgment emails
5. Upload to Drive
6. Provide a summary report

## Notes

- This skill works with Gmail and Google Drive MCP servers
- Facturas are typically in Spanish-speaking contexts, but adapt language as needed
- Always maintain professional tone in automated responses
- Ensure privacy and security when handling financial documents
