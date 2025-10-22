---
name: linkedin-posting
description: Automate posting to LinkedIn using browser automation. Use when publishing posts to LinkedIn or managing LinkedIn content workflow.
version: 1.0.0
dependencies: ["@playwright/mcp"]
---

# LinkedIn Posting Skill

## Overview
This skill provides a step-by-step workflow for posting content to LinkedIn using MCP Playwright browser automation. It handles authentication, navigation, content entry, and publishing.

**Keywords**: linkedin, posting, publish, automation, browser, playwright

## Prerequisites

- MCP Playwright server must be configured and running
- User must have LinkedIn account credentials
- Content must be prepared before posting

## Workflow Steps

### Step 1: Prepare Content

Before initiating browser automation:

1. **Verify content is ready**
   - Post text is finalized
   - Hashtags are selected
   - Any images/media are accessible
   - Tagged profiles are identified

2. **Confirm posting details**
   - Post visibility (Public/Connections/Private)
   - Schedule or post immediately
   - Comments enabled/disabled

### Step 2: Launch Browser and Navigate

Use Playwright MCP to:

1. **Open LinkedIn**
   ```
   Navigate to https://www.linkedin.com
   ```

2. **Handle authentication**
   - If not logged in, wait for user to log in manually
   - Cookies will persist for the session
   - Confirm successful login by checking for home feed

3. **Navigate to post creation**
   - Look for "Start a post" button/box
   - Click to open post composer

### Step 3: Locate Post Composer Elements

Identify key elements using Playwright selectors:

**Common selectors** (may vary - verify in browser):
- Post text area: `[contenteditable="true"]` or `.ql-editor`
- Add photo button: `[aria-label*="Add a photo"]` or `[data-test-icon="image-medium"]`
- Post button: `button[aria-label*="Post"]` or `button:has-text("Post")`
- Visibility dropdown: `[aria-label*="visibility"]`
- More options: `[aria-label="More"]`

**Strategy**:
- Use accessibility attributes (aria-label) when available
- Combine selectors for robustness
- Verify elements are visible before interaction

### Step 4: Enter Content

1. **Click into text area**
   - Ensure focus is in the editor
   - Wait for editor to be ready

2. **Type the post content**
   - Enter main text content
   - Include line breaks as needed
   - Add hashtags at the end

3. **Add mentions if needed**
   - Type @ followed by name
   - Wait for autocomplete dropdown
   - Select correct profile

4. **Add media if applicable**
   - Click "Add photo" or media button
   - Handle file upload dialog
   - Wait for upload completion
   - Add alt text for images

### Step 5: Configure Post Settings

1. **Set visibility** (if not default)
   - Click visibility dropdown
   - Select: Public, Connections, or specific audience
   - Confirm selection

2. **Additional settings**
   - Enable/disable comments if needed
   - Enable/disable resharing if needed
   - Add post to newsletter (if applicable)

### Step 6: Review and Publish

1. **Preview the post**
   - Verify all content appears correctly
   - Check formatting and line breaks
   - Verify media attachments
   - Confirm hashtags and mentions

2. **Publish**
   - Click "Post" button
   - Wait for confirmation
   - Verify post appears in feed

3. **Capture confirmation**
   - Take screenshot of published post
   - Note post URL if needed
   - Confirm timestamp

### Step 7: Post-Publishing Actions

1. **Monitor initial engagement** (optional)
   - Check for immediate comments
   - Respond to early engagement

2. **Document the post**
   - Save post URL
   - Record publish time
   - Note any metrics

## Error Handling

### Common Issues and Solutions

**Login Issues**
- Problem: Not logged in
- Solution: Pause automation, allow user to log in manually, resume

**Element Not Found**
- Problem: Selector doesn't match current page
- Solution: Use accessibility tree to find current selectors, update approach

**Timeout Errors**
- Problem: Page slow to load
- Solution: Increase wait times, verify network connection

**Post Button Disabled**
- Problem: Content validation failed
- Solution: Check for error messages, verify content meets requirements

**Upload Failures**
- Problem: Media file not uploading
- Solution: Verify file format/size, retry upload, check permissions

## Detailed Instructions

When asked to post to LinkedIn:

1. **Confirm prerequisites**
   - Ask user if they want to post now
   - Verify content is ready
   - Check if user is logged into LinkedIn

2. **Use Playwright MCP tools**
   - Explicitly state you're using "playwright mcp"
   - Launch browser with: navigate to linkedin.com
   - Wait for page load

3. **Handle authentication gracefully**
   - Check if login is needed
   - If yes, inform user and wait
   - Confirm when ready to proceed

4. **Navigate step-by-step**
   - Find and click "Start a post"
   - Wait for composer to open
   - Verify editor is ready

5. **Enter content carefully**
   - Click into text editor
   - Type content preserving formatting
   - Add hashtags and mentions

6. **Add media if requested**
   - Click add photo/media button
   - Handle upload process
   - Wait for confirmation

7. **Review before posting**
   - Read back the content to user
   - Ask for confirmation
   - Make edits if needed

8. **Publish and confirm**
   - Click Post button
   - Wait for success confirmation
   - Capture post URL or screenshot

9. **Report results**
   - Confirm successful posting
   - Provide post URL
   - Note any issues encountered

## Best Practices

### Automation Strategy
- **Be patient**: Wait for elements to be fully loaded
- **Verify each step**: Confirm success before proceeding
- **Use stable selectors**: Prefer aria-labels over classes
- **Handle failures gracefully**: Provide clear error messages

### User Experience
- **Keep user informed**: Explain each step as you proceed
- **Ask for confirmation**: Before final posting, confirm with user
- **Provide feedback**: Share what's happening in the browser
- **Save work**: If something fails, preserve the content

### Security and Privacy
- **Never store credentials**: User logs in manually
- **Respect session privacy**: Don't expose cookies or tokens
- **Handle sensitive content**: Treat all post content as confidential
- **Clear browser data**: Close session when done if requested

## Example Playwright Commands

### Navigate to LinkedIn
```
Use playwright to navigate to https://www.linkedin.com
```

### Click Start Post
```
Use playwright to click the element with aria-label containing "Start a post"
```

### Type in Editor
```
Use playwright to type in the contenteditable element: [content text]
```

### Upload Image
```
Use playwright to click the add photo button, then upload file: [file path]
```

### Click Post Button
```
Use playwright to click the button with text "Post"
```

### Take Screenshot
```
Use playwright to take a screenshot of the current page
```

## Troubleshooting Guide

### Issue: Can't find post composer
**Symptoms**: "Start a post" button not found
**Solutions**:
1. Verify user is on LinkedIn home feed
2. Check if logged in successfully
3. Try refreshing the page
4. Look for alternative selectors

### Issue: Text not entering correctly
**Symptoms**: Content appears incomplete or malformed
**Solutions**:
1. Click into editor and wait before typing
2. Type slowly with delays between sections
3. Use paste if typing fails
4. Check for character limits

### Issue: Post button disabled
**Symptoms**: Cannot click Post button
**Solutions**:
1. Verify minimum content requirements met
2. Check for error messages in composer
3. Ensure all required fields completed
4. Try adding more text if too short

### Issue: Media upload failing
**Symptoms**: Image doesn't upload or shows error
**Solutions**:
1. Verify file format (JPG, PNG, GIF)
2. Check file size (max 5MB for images)
3. Ensure file path is accessible
4. Try different file if corrupted

## Safety and Compliance

### LinkedIn Terms of Service
- Post content must comply with LinkedIn Professional Community Policies
- No spam, misleading information, or prohibited content
- Respect intellectual property rights
- Maintain professional conduct

### Automation Guidelines
- Use automation responsibly and sparingly
- Don't post too frequently (appears spammy)
- Monitor for any account warnings
- Stop if LinkedIn blocks automation

### Content Guidelines
- Verify content accuracy before posting
- Respect copyright and attribution
- Include appropriate disclosures
- Tag people only when relevant and appropriate

## Integration with Other Skills

### Works with linkedin-writing skill
When both skills are active:
1. Use `linkedin-writing` skill to draft content
2. Review and finalize the post
3. Use `linkedin-posting` skill to publish
4. Combined workflow provides end-to-end solution

### Example Combined Usage
```
User: "Write and post a LinkedIn update about our new product launch"

Step 1: Activate linkedin-writing skill
- Draft post with hook, body, CTA
- Include relevant hashtags
- Ensure professional tone

Step 2: User reviews and approves

Step 3: Activate linkedin-posting skill
- Launch browser with Playwright
- Navigate to LinkedIn
- Enter the drafted content
- Publish the post
```

## Success Criteria

A successful LinkedIn post automation includes:

- [ ] Browser launched successfully
- [ ] User authenticated (or already logged in)
- [ ] Post composer opened
- [ ] Content entered correctly with formatting preserved
- [ ] Media uploaded successfully (if applicable)
- [ ] Post settings configured as requested
- [ ] Post published without errors
- [ ] Confirmation received (screenshot or URL)
- [ ] User notified of successful posting

## Notes

- LinkedIn's UI may change; selectors should be verified
- Some features may vary by account type (free vs. premium)
- Rate limiting may apply for frequent posts
- Always inform user before taking automated actions
