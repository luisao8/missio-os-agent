# General Purpose AI Agent - Project Context

## Overview

This project is building a **general-purpose autonomous AI agent** powered by Claude Code, designed to automate complex workflows across multiple platforms and services. The agent combines two powerful extensibility mechanisms:

1. **Claude Skills** - Custom workflow capabilities that teach Claude domain-specific expertise
2. **MCP Servers** - External tool integrations via the Model Context Protocol

Together, these technologies transform Claude from a general-purpose assistant into a specialized, autonomous agent capable of handling real-world tasks across email, calendar, project management, document creation, and web automation.

---

## Architecture: Skills + MCPs

### What are Claude Skills?

**Claude Skills** are modular, filesystem-based capabilities that package instructions, workflows, and best practices. They work through progressive disclosure:

- **Level 1 (Metadata)**: Always loaded - Skill name and description (~100 tokens/skill)
- **Level 2 (Instructions)**: Loaded when triggered - Main SKILL.md with procedures
- **Level 3 (Resources)**: Loaded as needed - Additional files, scripts, templates

Skills exist as directories in `.claude/skills/`, each containing a `SKILL.md` file with YAML frontmatter:

```yaml
---
name: Skill Name
description: What it does and when to use it
---

# Instructions
Step-by-step guidance for Claude to follow
```

**Key benefit**: Claude only loads what's needed, when it's needed. You can have dozens of skills with minimal context overhead.

### What are MCP Servers?

**MCP (Model Context Protocol)** servers are programs that expose capabilities through three standardized interfaces:

1. **Tools** - Functions Claude can actively call (e.g., send email, create calendar event)
2. **Resources** - Passive data sources for context (e.g., file contents, database schemas)
3. **Prompts** - Pre-built instruction templates (e.g., "Plan a vacation")

MCP servers are configured in `.mcp.json` and run as background processes. They communicate with Claude via stdio or HTTP, providing seamless integration with external services.

**Key benefit**: Extend Claude's capabilities without modifying code. Each server is an independent module that can be added, removed, or updated.

---

## What We're Building

### Vision

A **fully autonomous AI assistant** that can:

- Monitor and manage email communications
- Schedule and coordinate meetings
- Manage project tasks across platforms
- Create and edit documents
- Automate web interactions (posting to social media, publishing content)
- Coordinate workflows across multiple services

### Design Principles

1. **Autonomy**: Agent should complete multi-step workflows without constant human intervention
2. **Context-Awareness**: Leverage email threads, calendar events, and project data to make intelligent decisions
3. **Modularity**: Each capability is a separate, reusable component (Skill or MCP)
4. **Privacy-First**: All data processing happens locally or through authorized OAuth
5. **Extensibility**: Easy to add new workflows (Skills) or integrations (MCPs)

---

## What We've Built So Far

### MCP Servers (7 Active Integrations)

#### 1. **Gmail MCP** (`gmail`)
- **Purpose**: Email management and automation
- **Technology**: Python stdio MCP
- **Location**: `MCP_servers/gmail-mcp/`
- **Capabilities**:
  - Read inbox, sent, and archived emails
  - Send emails with attachments
  - Search email by query
  - Label and organize messages
  - Extract email threads and conversations
- **Authentication**: OAuth 2.0 via Google Cloud credentials

#### 2. **Google Calendar MCP** (`google-calendar`)
- **Purpose**: Calendar event management
- **Technology**: Python stdio MCP
- **Location**: `MCP_servers/calendar-mcp/`
- **Capabilities**:
  - List events by date range
  - Create events with attendees
  - Update and delete events
  - Generate Google Meet links
  - Find free time slots
  - Manage event reminders
- **Authentication**: OAuth 2.0 via Google Cloud credentials

#### 3. **Google Meet MCP** (`google-meet`)
- **Purpose**: Video conferencing automation
- **Technology**: Python stdio MCP
- **Location**: `MCP_servers/meet-mcp/`
- **Capabilities**:
  - Create meeting spaces with auto-transcription
  - List past meetings
  - Retrieve meeting transcripts
  - Extract conversation insights
- **Authentication**: OAuth 2.0 via Google Cloud credentials

#### 4. **Google Drive MCP** (`drive`)
- **Purpose**: File storage and sharing
- **Technology**: Python stdio MCP
- **Location**: `MCP_servers/drive-mcp/`
- **Capabilities**:
  - List files and folders
  - Upload and download files
  - Create folders
  - Share files with permissions
  - Search across Drive
  - Manage file metadata
- **Authentication**: OAuth 2.0 via Google Cloud credentials

#### 5. **Google Docs MCP** (`docs`)
- **Purpose**: Document creation and editing
- **Technology**: Python stdio MCP
- **Location**: `MCP_servers/docs-mcp/`
- **Capabilities**:
  - Create new documents
  - Read document content
  - Append and insert text
  - Replace text globally
  - Format documents
  - Get document metadata
- **Authentication**: OAuth 2.0 via Google Cloud credentials

#### 6. **Trello MCP** (`trello`)
- **Purpose**: Project and task management
- **Technology**: Node.js stdio MCP
- **Location**: `MCP_servers/trello-mcp-server/`
- **Capabilities**:
  - List boards, lists, and cards
  - Create and update cards
  - Move cards between lists
  - Add comments and attachments
  - Manage checklists
  - Archive cards and lists
  - Set due dates and labels
- **Authentication**: API Key + Token (via .env)

#### 7. **Playwright MCP** (`playwright`)
- **Purpose**: Web browser automation
- **Technology**: HTTP MCP with Chrome extension
- **Mode**: Extension mode (connects to existing Chrome)
- **Capabilities**:
  - Navigate websites
  - Fill forms and click elements
  - Take screenshots
  - Extract page content
  - Handle authentication cookies
  - Automate multi-step web workflows
- **Special Feature**: Uses existing Chrome session with all logged-in accounts

### Claude Skills (7 Custom Workflows)

#### 1. **Create Meeting** (`create_meeting/`)
- **Purpose**: Automated meeting scheduling with context awareness
- **Workflow**:
  1. Gather meeting requirements (title, date, time, topic)
  2. Find attendee emails from Gmail if not provided
  3. Generate meeting description with agenda
  4. Create Google Meet link
  5. Send calendar invitations
  6. Provide confirmation summary
- **MCP Dependencies**: Gmail, Google Calendar
- **Status**: Defined in `create_meeting/SKILL.md`

#### 2. **Review Gmail for Missed Responses** (`review_gmail_inbox_for_missed_responses/`)
- **Purpose**: Audit inbox for emails requiring responses
- **Workflow**:
  1. Determine time range (default: 7 days)
  2. Access and filter Gmail inbox
  3. Analyze each email (skip newsletters, automated messages)
  4. Categorize by priority (High/Medium/Low)
  5. Generate detailed report with recommendations
- **MCP Dependencies**: Gmail
- **Status**: Defined in `review_gmail_inbox_for_missed_responses/SKILL.md`

#### 3. **LinkedIn Writing** (`.claude/skills/linkedin-writing/`)
- **Purpose**: Professional LinkedIn content creation guidelines
- **Installed**: Yes (active in Claude Code)

#### 4. **LinkedIn Posting** (`.claude/skills/linkedin-posting/`)
- **Purpose**: Automate posting to LinkedIn
- **MCP Dependencies**: Playwright
- **Installed**: Yes (active in Claude Code)

#### 5. **Substack Posting** (`.claude/skills/substack-posting/`)
- **Purpose**: Automate publishing to Substack
- **MCP Dependencies**: Playwright
- **Installed**: Yes (active in Claude Code)

#### 6. **Review Gmail for Missed Facturas** (`.claude/skills/review_gmail_inbox_for_missed_facturas/`)
- **Purpose**: Specialized workflow for invoice tracking
- **Installed**: Yes (active in Claude Code)

#### 7. **Missio Drive Structure** (`.claude/skills/missio_drive_structure/`)
- **Purpose**: Organizational knowledge about Drive folder structure
- **Installed**: Yes (active in Claude Code)

---

## Technical Setup

### Google APIs Configuration
- **Project**: `missio-final-os`
- **Enabled APIs**:
  - Google Calendar API
  - Google Docs API
  - Google Drive API
  - Gmail API
  - Google Meet API (Workspace API)
- **OAuth Client ID**: `934746090453-52nb7981t04t2jiu9avcocvaoij0k8mf.apps.googleusercontent.com`
- **Credentials Location**: `MCP_servers/google-credentials/credentials.json`

### Playwright Extension Setup
- **Extension**: Playwright MCP Bridge
- **Purpose**: Connect to existing Chrome with logged-in sessions
- **Benefit**: No manual logins needed for LinkedIn, Substack, etc.
- **Configuration**: `.mcp.json` has `--extension` flag enabled

### Environment Variables
- `.env.example` provides template
- Trello API credentials via environment
- Google credentials via OAuth files

---

## Project Goals & Roadmap

### Current Capabilities ✅
- Email monitoring and response tracking
- Automated meeting scheduling with context
- Calendar event management
- Document creation and editing
- File management in Drive
- Task tracking in Trello
- Web automation with authenticated sessions
- Meeting transcription and analysis

### Planned Features 🚧
- Automated email response drafting
- Smart notification summarization
- Cross-platform task synchronization
- Advanced email categorization and filing
- Automated content publishing workflows
- Meeting notes generation from transcripts
- Invoice and document processing automation
- Proactive scheduling suggestions

### Future Integrations 🔮
- Slack MCP for team communication
- Notion MCP for knowledge management
- GitHub MCP for code and project tracking
- Stripe/Payment MCPs for financial automation
- More specialized Skills for domain expertise

---

## How It Works: Example Workflow

### User Request
> "Schedule a meeting with John from Acme Corp next Tuesday at 2pm to discuss the Q4 proposal"

### Agent Execution
1. **Skill Triggered**: `create_meeting` skill loaded
2. **MCP: Gmail** - Search for "John Acme Corp" emails
3. **MCP: Gmail** - Extract john@acmecorp.com from results
4. **Skill Logic**: Generate meeting agenda based on "Q4 proposal" context
5. **MCP: Calendar** - Create event for next Tuesday 2pm
6. **MCP: Calendar** - Generate Google Meet link
7. **MCP: Calendar** - Send invitations to john@acmecorp.com
8. **Confirmation**: Display meeting summary with link

### Behind the Scenes
- **Context efficiency**: Only `create_meeting` skill loaded (~5k tokens)
- **Tool orchestration**: 3 MCP servers coordinated seamlessly
- **Autonomous execution**: No human intervention after initial request
- **Privacy**: All data stays in user's authorized accounts

---

## Key Insights for Other Claudes

When working with this codebase:

1. **Skills vs MCPs**:
   - Use **Skills** for workflows and procedures (how to do things)
   - Use **MCPs** for external integrations (what tools are available)

2. **Progressive Disclosure**:
   - Don't worry about loading too many skills - only active ones consume context
   - Reference additional files in skills as needed

3. **Multi-Server Workflows**:
   - Many tasks require coordinating multiple MCPs
   - Example: Creating meetings needs both Gmail (find contacts) and Calendar (create event)

4. **Authentication is Handled**:
   - All Google services use shared OAuth credentials
   - Trello uses API key/token
   - Playwright uses existing Chrome sessions

5. **File Locations**:
   - Skills (active): `.claude/skills/`
   - Skills (in development): Project root directories
   - MCPs: `MCP_servers/`
   - Configuration: `.mcp.json`
   - Credentials: `MCP_servers/google-credentials/`

6. **Extending the Agent**:
   - Add new Skills: Create directory with `SKILL.md` in `.claude/skills/`
   - Add new MCPs: Install in `MCP_servers/`, configure in `.mcp.json`

---

## Documentation Files

- `MCP_SETUP.md` - Complete MCP server setup guide
- `GOOGLE_APIS_SETUP.md` - Google Cloud and OAuth configuration
- `PLAYWRIGHT_EXTENSION_SETUP.md` - Browser automation setup
- Individual skill `SKILL.md` files - Workflow instructions
- MCP server READMEs - Server-specific documentation

---

## Security & Privacy

### Credentials Management
- OAuth tokens stored in `MCP_servers/google-credentials/`
- Trello credentials in `.env` (gitignored)
- Never commit tokens or API keys

### Consent & Control
- All MCP tools require explicit permission
- Gmail/Calendar access limited to authorized scopes
- Browser automation only on approved sites

### Data Handling
- All processing happens locally or in authorized cloud accounts
- No third-party data sharing
- Email content accessed only when needed for specific tasks

---

## For Future Development

This project demonstrates how to build a **real-world autonomous AI agent** by:

1. Combining Skills (procedural knowledge) with MCPs (tool access)
2. Creating workflows that span multiple services
3. Maintaining context efficiency through progressive disclosure
4. Respecting user privacy and control

The architecture is designed to be **extensible** - adding new capabilities is as simple as:
- Writing a new Skill (markdown file with instructions)
- Installing a new MCP server (configuration in `.mcp.json`)

The agent continuously improves as new Skills and MCPs are added, without requiring core code changes.

---

**Version**: 1.0
**Last Updated**: October 2025
**Active MCPs**: 7
**Active Skills**: 7
**Status**: Production-ready for personal productivity automation
