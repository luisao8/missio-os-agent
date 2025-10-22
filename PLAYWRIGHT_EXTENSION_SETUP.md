# Playwright MCP Bridge Extension Setup

## Overview

The Playwright MCP Bridge extension allows Claude to connect to your **existing Chrome browser** with all your logged-in sessions, cookies, and authentication intact. This means no more manual logins when automating LinkedIn, Substack, or other websites.

## Benefits

✅ **Automatic Authentication** - Uses your existing logged-in sessions
✅ **No Empty Browser** - Connects to your active Chrome tabs
✅ **Cookies Preserved** - All your browser state is available
✅ **Seamless Integration** - Claude can work with already-open tabs

---

## Installation Instructions

### Step 1: Download the Extension

1. Go to the Playwright MCP releases page:
   ```
   https://github.com/microsoft/playwright-mcp/releases
   ```

2. Download the **latest extension package** (look for a `.zip` file containing the extension)
   - Alternatively, clone the repo and navigate to the `extension/` directory:
     ```bash
     git clone https://github.com/microsoft/playwright-mcp.git
     cd playwright-mcp/extension
     ```

### Step 2: Install in Chrome

1. Open Chrome and navigate to:
   ```
   chrome://extensions/
   ```

2. Enable **Developer mode** (toggle in the top-right corner)

3. Click **"Load unpacked"**

4. Select the extension directory from Step 1
   - If you downloaded a `.zip`, extract it first
   - If you cloned the repo, select the `playwright-mcp/extension` folder

5. The **Playwright MCP Bridge** extension should now appear in your extensions list

6. Pin the extension to your toolbar (optional, for easy access)

### Step 3: Configuration (Already Done ✅)

Your `.mcp.json` has already been updated with the `--extension` flag:

```json
{
  "playwright": {
    "command": "npx",
    "args": ["-y", "@playwright/mcp@latest", "--extension"],
    "env": {}
  }
}
```

This tells Playwright MCP to connect to your existing Chrome browser instead of launching a new isolated instance.

### Step 4: Restart Claude Code

```bash
# Close and reopen Claude Code completely
# The extension mode will now be active
```

---

## How It Works

### Before (without extension):
```
Claude → Playwright → New isolated browser → No cookies/auth → Manual login required
```

### After (with extension):
```
Claude → Playwright → Your active Chrome → All cookies/auth → Auto-logged in ✅
```

When Claude needs to use the browser, it will:
1. Connect to your running Chrome instance
2. Present a tab selection interface
3. Work with the tab you choose (or create a new one)
4. Leverage all your existing authentication

---

## Usage Example

**User**: *"Post this to LinkedIn"*

**Claude** (behind the scenes):
1. Detects browser automation needed
2. Connects to your Chrome with the extension
3. Finds LinkedIn tab (or opens new one)
4. You're already logged in ✅
5. Posts the content

**No manual login required!**

---

## Verification

### Test the Extension

1. Make sure Chrome is running
2. Make sure you're logged into LinkedIn, Substack, etc.
3. In Claude Code, ask: *"Open LinkedIn in the browser"*
4. Claude should connect to your existing Chrome session

### Troubleshooting

**Extension not appearing in Chrome:**
- Verify Developer mode is enabled
- Check that you selected the correct folder
- Look for errors in `chrome://extensions/`

**Playwright not connecting:**
- Ensure Chrome is running before Claude tries to connect
- Restart Claude Code after installing the extension
- Check `.mcp.json` has the `--extension` flag

**Tab selection not appearing:**
- The first time Claude uses the browser, you'll see a tab selection interface
- Choose which tab to control, or create a new one

---

## Security Notes

### What the Extension Does:
- Allows Playwright MCP to communicate with Chrome via the extension API
- Provides read/write access to tabs you explicitly select
- Only active when Claude is using browser automation

### What It Does NOT Do:
- Does not send data to external servers
- Does not run unless Claude requests browser automation
- Only works with tabs you authorize

### Privacy:
- Your browser data stays local
- Extension is open-source (review at https://github.com/microsoft/playwright-mcp)
- You control which tabs Claude can interact with

---

## Advanced Configuration

### Limit Browser Access

If you want to restrict which websites Claude can access via the browser, add to `.mcp.json`:

```json
{
  "playwright": {
    "command": "npx",
    "args": [
      "-y",
      "@playwright/mcp@latest",
      "--extension",
      "--allowed-origins", "https://linkedin.com;https://substack.com"
    ],
    "env": {}
  }
}
```

### Block Specific Sites

```json
{
  "playwright": {
    "command": "npx",
    "args": [
      "-y",
      "@playwright/mcp@latest",
      "--extension",
      "--blocked-origins", "https://example-to-block.com"
    ],
    "env": {}
  }
}
```

---

## Skills That Benefit

These skills will now work seamlessly with your authenticated browser:

1. **`linkedin-posting`** - No manual LinkedIn login needed
2. **`substack-posting`** - Auto-authenticated for publishing
3. Any browser automation task requiring login

---

## Additional Resources

- **Extension Source**: https://github.com/microsoft/playwright-mcp/tree/main/extension
- **Playwright MCP Docs**: https://github.com/microsoft/playwright-mcp
- **Chrome Extension Management**: `chrome://extensions/`

---

## Status

✅ Configuration updated in `.mcp.json`
⏳ Extension installation (follow steps above)
⏳ Chrome restart required
⏳ Claude Code restart required

After completing the installation steps, your agent will have **automatic authentication** for all browser automation tasks! 🚀
