# General Assistant - MCP Configuration

This project is configured with **Model Context Protocol (MCP)** servers to extend Claude's capabilities with external tools and services.

## 📦 Configured MCP Servers

### 1. **Playwright** - Browser Automation
- **Purpose**: Automate web browser interactions for posting to LinkedIn and Substack
- **Type**: HTTP MCP Server
- **Command**: `npx @playwright/mcp@latest`
- **No credentials required**

### 2. **Google Calendar** - Calendar Management
- **Purpose**: View, create, update, and manage Google Calendar events
- **Type**: Python stdio MCP Server
- **Location**: `MCP_servers/calendar-mcp/`
- **Entry Point**: `run_server.py`
- **Credentials**: OAuth via `google-credentials/credentials.json`

### 3. **Gmail** - Email Management
- **Purpose**: Read, send, and manage Gmail messages
- **Type**: Python stdio MCP Server
- **Location**: `MCP_servers/gmail-mcp/`
- **Entry Point**: Python module `gmail`
- **Credentials**: OAuth via `google-credentials/credentials.json`

### 4. **Trello** - Project Management
- **Purpose**: Manage Trello boards, lists, and cards
- **Type**: Node.js stdio MCP Server
- **Location**: `MCP_servers/trello-mcp-server/`
- **Entry Point**: `dist/index.js`
- **Credentials**: API Key and Token (environment variables)

## 🔧 Configuration Files

### `.mcp.json` (Project Root)
Main MCP configuration file with all server definitions. This file is **version controlled** and shared with the team.

### `.env.example`
Template for environment variables. Copy to `.env` and fill in your credentials:
```bash
cp .env.example .env
```

### `.claude/skills/`
Contains Claude Skills that define workflows and writing styles:
- `linkedin-writing/` - LinkedIn content writing guidelines
- `linkedin-posting/` - LinkedIn posting automation workflow
- `substack-posting/` - Substack publishing automation workflow

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10+ installed
- Node.js 18+ installed
- Google Cloud account (for Calendar/Gmail)
- Trello account (for Trello MCP)

### Step 1: Install Python Dependencies

#### Calendar MCP
```bash
cd MCP_servers/calendar-mcp
pip3 install -r requirements.txt
```

#### Gmail MCP
```bash
cd MCP_servers/gmail-mcp
pip3 install -e .
# Or with uv:
uv pip install -e .
```

### Step 2: Install Node.js Dependencies

#### Trello MCP
```bash
cd MCP_servers/trello-mcp-server
npm install
npm run build
```

### Step 3: Configure Google OAuth (Calendar & Gmail)

1. **Create Google Cloud Project**
   - Go to [Google Cloud Console](https://console.cloud.google.com)
   - Create new project or select existing

2. **Enable APIs**
   - Enable **Google Calendar API**
   - Enable **Gmail API**

3. **Create OAuth 2.0 Credentials**
   - Go to **APIs & Services > Credentials**
   - Click **Create Credentials > OAuth client ID**
   - Choose **Desktop application**
   - Download the JSON file
   - Save as `MCP_servers/google-credentials/credentials.json`

4. **First Authentication**
   ```bash
   # Test Calendar MCP
   cd MCP_servers/calendar-mcp
   python3 run_server.py
   # Browser will open for OAuth - complete the flow

   # Test Gmail MCP
   cd MCP_servers/gmail-mcp
   python3 -m gmail
   # Browser will open for OAuth - complete the flow
   ```

### Step 4: Configure Trello API

1. **Get Trello Credentials**
   - Visit [Trello Power-Ups Admin](https://trello.com/power-ups/admin)
   - Generate API Key
   - Generate Token

2. **Set Environment Variables**
   ```bash
   # Create .env file from template
   cp .env.example .env

   # Edit .env and add your credentials:
   TRELLO_API_KEY=your_actual_api_key
   TRELLO_TOKEN=your_actual_token
   ```

### Step 5: Verify Configuration

After setup, restart Claude Code and verify MCP servers:

```bash
# In Claude Code, run:
/mcp
```

You should see all four servers listed:
- ✅ playwright
- ✅ google-calendar
- ✅ gmail
- ✅ trello

## 📖 Usage Examples

### LinkedIn Posting Workflow

```
"Write a LinkedIn post about AI automation and post it"

Claude will:
1. Use linkedin-writing skill to draft professional content
2. Show you the draft for approval
3. Use playwright MCP to open LinkedIn
4. Use linkedin-posting skill to navigate and publish
```

### Substack Publishing

```
"Publish this article to Substack with title 'AI Trends 2025'"

Claude will:
1. Use playwright MCP to open Substack editor
2. Use substack-posting skill to fill in content
3. Configure settings and publish
```

### Calendar Management

```
"What meetings do I have tomorrow?"
"Create a meeting for Monday at 2pm called 'Team Sync'"
"Find free time slots next week"

Claude will use google-calendar MCP server
```

### Gmail Operations

```
"Show me unread emails from today"
"Send an email to john@example.com about the project update"
"Search for emails about invoice"

Claude will use gmail MCP server
```

### Trello Management

```
"Show me all cards in my 'TODO' board"
"Create a new card in the Backlog list"
"Move card to Done"

Claude will use trello MCP server
```

## 🔒 Security Notes

### Credentials Storage
- **Google OAuth tokens**: Stored in `MCP_servers/google-credentials/`
- **Trello credentials**: Stored in `.env` (NOT version controlled)
- **Never commit** `.env` or token files to git

### .gitignore Recommendations
The following should be in your `.gitignore`:
```
.env
MCP_servers/google-credentials/token*.json
MCP_servers/calendar-mcp/token.pickle
MCP_servers/gmail-mcp/token.pickle
```

## 🐛 Troubleshooting

### MCP Server Not Appearing

1. **Verify configuration**:
   ```bash
   cat .mcp.json
   ```

2. **Check file paths are absolute**
   - All paths in `.mcp.json` should be full absolute paths
   - Use `pwd` to get current directory path

3. **Restart Claude Code**
   - Configuration changes require full restart

### Python MCP Server Errors

**Error: "No module named 'mcp'"**
```bash
pip3 install mcp
```

**Error: "credentials.json not found"**
- Verify file exists in `MCP_servers/google-credentials/`
- Check path in `.mcp.json` is correct

**Error: "Permission denied"**
```bash
chmod +x MCP_servers/calendar-mcp/run_server.py
```

### Node.js MCP Server Errors

**Error: "Cannot find module"**
```bash
cd MCP_servers/trello-mcp-server
npm install
npm run build
```

**Error: "TRELLO_API_KEY not set"**
- Check `.env` file exists
- Verify environment variables are set correctly
- Restart Claude Code after changing `.env`

### Browser Automation Issues

**Playwright not launching browser**
```bash
npx playwright install chromium
```

**Authentication issues**
- Log in manually when browser opens
- Cookies persist for the session
- Session tokens expire - log in again if needed

## 📝 Project Structure

```
general_assistant/
├── .mcp.json                      # MCP server configuration
├── .env.example                   # Environment variables template
├── .env                          # Your actual credentials (not in git)
├── MCP_SETUP.md                  # This file
├── .claude/
│   └── skills/
│       ├── linkedin-writing/      # LinkedIn content skill
│       ├── linkedin-posting/      # LinkedIn automation skill
│       └── substack-posting/      # Substack automation skill
└── MCP_servers/
    ├── calendar-mcp/             # Google Calendar MCP
    ├── gmail-mcp/                # Gmail MCP
    ├── trello-mcp-server/        # Trello MCP
    └── google-credentials/        # OAuth credentials
        └── credentials.json
```

## 🔄 Updating MCP Servers

### Update Playwright
```bash
# Automatically uses latest via npx
# Or specify version in .mcp.json:
"args": ["-y", "@playwright/mcp@1.2.3"]
```

### Update Python MCP Servers
```bash
cd MCP_servers/calendar-mcp
git pull  # if using git
pip3 install -r requirements.txt --upgrade

cd MCP_servers/gmail-mcp
git pull
pip3 install -e . --upgrade
```

### Update Trello MCP
```bash
cd MCP_servers/trello-mcp-server
git pull
npm install
npm run build
```

## 📚 Additional Resources

### Documentation
- [MCP Official Docs](https://modelcontextprotocol.io/)
- [Claude Code MCP Guide](https://docs.claude.com/en/docs/claude-code/mcp)
- [Playwright MCP](https://github.com/microsoft/mcp)

### MCP Server Repositories
- [Calendar MCP](./MCP_servers/calendar-mcp/README.md)
- [Gmail MCP](./MCP_servers/gmail-mcp/README.md)
- [Trello MCP](./MCP_servers/trello-mcp-server/README.md)

## 🆘 Need Help?

If you encounter issues:

1. Check the troubleshooting section above
2. Review MCP server logs in Claude Code
3. Verify all dependencies are installed
4. Ensure credentials are properly configured
5. Try `/mcp` command to see server status

## ✅ Verification Checklist

Before using the assistant, verify:

- [ ] All Python dependencies installed
- [ ] All Node.js dependencies installed
- [ ] Google OAuth credentials configured
- [ ] Trello API credentials set in `.env`
- [ ] All MCP servers show as enabled in `/mcp`
- [ ] Test each MCP with a simple command
- [ ] Skills are loaded (check with natural language request)

---

**Note**: This setup provides your Claude assistant with powerful capabilities. Always verify actions before they're executed, especially when posting to social media or sending emails!
