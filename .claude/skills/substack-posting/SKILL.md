---
name: substack-posting
description: Automate posting articles to Substack using browser automation. Use when publishing newsletter posts, articles, or managing Substack content workflow.
version: 1.0.0
dependencies: ["@playwright/mcp"]
---

# Substack Posting Skill

## Overview
This skill provides a comprehensive workflow for posting articles and newsletters to Substack using MCP Playwright browser automation. It handles authentication, article creation, formatting, and publishing.

**Keywords**: substack, newsletter, article, posting, publish, automation, browser, playwright

## Prerequisites

- MCP Playwright server must be configured and running
- User must have Substack account with publication access
- Article content must be prepared (title, body, subtitle, etc.)
- Images/media files accessible if needed

## Substack Post Components

### Required Elements
- **Title**: Article headline (compelling and clear)
- **Subtitle**: Brief description or hook (optional but recommended)
- **Body**: Main article content (formatted text)

### Optional Elements
- **Cover image**: Featured image for the post
- **Post settings**: Publish/Draft, Email to subscribers
- **SEO settings**: Custom URL slug, description
- **Social preview**: Custom social media preview image/text

## Workflow Steps

### Step 1: Prepare Content

Before initiating browser automation:

1. **Article components ready**
   - Title finalized
   - Subtitle crafted
   - Body content complete and formatted
   - Cover image selected (if using)
   - Any embedded images prepared

2. **Publishing decisions made**
   - Publish now or save as draft?
   - Send to email subscribers?
   - Make post free or paid-only?
   - Enable comments?

3. **Formatting requirements**
   - Markdown or rich text?
   - Headers structured properly
   - Links formatted
   - Images with alt text
   - Code blocks (if applicable)

### Step 2: Launch Browser and Navigate

Use Playwright MCP to:

1. **Open Substack**
   ```
   Navigate to https://substack.com
   ```

2. **Navigate to your publication**
   - Go to your publication's writer dashboard
   - Or navigate directly to: `https://[your-publication].substack.com/publish`

3. **Handle authentication**
   - If not logged in, pause for user to log in manually
   - Cookies persist for the session
   - Confirm successful login by checking for dashboard

4. **Start new post**
   - Click "New post" button
   - Wait for editor to load

### Step 3: Locate Editor Elements

Identify key elements using Playwright selectors:

**Common selectors** (may vary - verify in browser):
- Title field: `input[placeholder*="Title"]` or `.post-title`
- Subtitle field: `input[placeholder*="Subtitle"]` or `.post-subtitle`
- Body editor: `.ProseMirror` or `[contenteditable="true"]`
- Cover image upload: `[aria-label*="Add cover image"]`
- Publish button: `button:has-text("Publish")` or `[data-testid="publish-button"]`
- Settings: `[aria-label*="Settings"]` or gear icon

**Strategy**:
- Use stable selectors (data attributes, aria-labels)
- Verify elements are visible and enabled
- Handle dynamic loading

### Step 4: Enter Article Content

1. **Enter title**
   - Click into title field
   - Clear any placeholder text
   - Type article title
   - Verify title appears correctly

2. **Enter subtitle**
   - Click into subtitle field
   - Type subtitle/description
   - This appears under title in post preview

3. **Enter body content**
   - Click into main editor
   - Paste or type content
   - Substack editor supports:
     - **Bold**: Cmd/Ctrl + B
     - **Italic**: Cmd/Ctrl + I
     - **Links**: Cmd/Ctrl + K
     - **Headers**: # for H1, ## for H2, ### for H3
     - **Lists**: -, *, or 1. at line start
     - **Quotes**: > at line start
     - **Code**: ` for inline, ``` for blocks

4. **Format content**
   - Apply formatting as needed
   - Add section headers
   - Insert links
   - Create lists or quotes

### Step 5: Add Media

1. **Upload cover image**
   - Click "Add cover image" or image upload area
   - Select file from file picker
   - Wait for upload completion
   - Crop/adjust if needed

2. **Insert images in body**
   - Place cursor where image should go
   - Type `/image` or click image button
   - Upload or paste image URL
   - Add alt text (accessibility)
   - Adjust size/alignment if needed

3. **Embed other media**
   - Videos: Use `/video` or paste YouTube/Vimeo URL
   - Tweets: Paste tweet URL on new line
   - Other embeds: Use appropriate slash commands

### Step 6: Configure Post Settings

Click Settings (gear icon) to access:

1. **Post options**
   - Post type: Default, Thread, Podcast
   - Publication section (if you have sections)
   - Custom URL slug
   - Post date (schedule or backdate)

2. **Audience settings**
   - Free post or paid subscriber-only
   - Enable/disable comments
   - Enable/disable likes

3. **Email settings**
   - Send to subscribers via email
   - Send to all or free/paid only
   - Custom email subject line
   - Custom email preview text

4. **SEO and social**
   - Meta description
   - Social preview image
   - Social preview text

### Step 7: Preview and Publish

1. **Preview the post**
   - Click "Preview" button
   - Review in post view
   - Check:
     - Title and subtitle display
     - Cover image shows correctly
     - Body formatting preserved
     - Images load properly
     - Links work correctly
     - Mobile view acceptable

2. **Make final checks**
   - Proofread all content
   - Verify settings are correct
   - Confirm publishing decision

3. **Publish or Save Draft**

   **To publish immediately:**
   - Click "Publish now" button
   - Confirm in dialog (if prompted)
   - Wait for success confirmation
   - Note the published URL

   **To save as draft:**
   - Click "Save draft" or back arrow
   - Confirm draft saved
   - Can return to edit later

4. **Capture confirmation**
   - Take screenshot of published post
   - Copy post URL
   - Note publish timestamp

### Step 8: Post-Publishing Actions

1. **Verify publication**
   - Visit the live post URL
   - Confirm all content appears correctly
   - Test on mobile if critical

2. **Share the post** (optional)
   - Substack provides share buttons
   - Copy link for sharing elsewhere
   - Use Substack's social share features

3. **Monitor engagement**
   - Check subscriber stats
   - Read and respond to comments
   - Note any immediate feedback

## Error Handling

### Common Issues and Solutions

**Authentication Problems**
- Problem: Not logged in or session expired
- Solution: Pause automation, have user log in, verify session, resume

**Editor Not Loading**
- Problem: Editor doesn't appear or is unresponsive
- Solution: Refresh page, clear cache, try different browser

**Content Not Saving**
- Problem: Typing doesn't persist or disappears
- Solution: Wait for editor ready state, type slowly, save frequently

**Image Upload Failures**
- Problem: Images won't upload or show errors
- Solution: Check file size (<10MB), verify format (JPG/PNG/GIF), retry upload

**Publish Button Disabled**
- Problem: Can't click publish
- Solution: Verify title is present (required), check for validation errors, ensure content saved

**Formatting Issues**
- Problem: Formatting not applied or appears wrong
- Solution: Use markdown syntax, verify editor mode, reapply formatting

## Detailed Instructions

When asked to post to Substack:

1. **Gather all content**
   - Confirm title, subtitle, and body are ready
   - Ask about cover image
   - Clarify publish vs. draft
   - Confirm email to subscribers

2. **Use Playwright MCP tools**
   - State you're using "playwright mcp"
   - Launch browser
   - Navigate to Substack publication dashboard

3. **Handle authentication**
   - Check if user is logged in
   - If not, pause and inform user
   - Wait for confirmation to proceed

4. **Create new post**
   - Click "New post" button
   - Wait for editor to fully load
   - Verify editor is ready for input

5. **Enter content systematically**
   - Start with title field
   - Move to subtitle
   - Then body content
   - Apply formatting as you go

6. **Add media**
   - Upload cover image first
   - Insert inline images in order
   - Verify all media loaded

7. **Configure settings**
   - Open settings panel
   - Set audience (free/paid)
   - Configure email options
   - Set SEO fields if provided

8. **Review thoroughly**
   - Click preview
   - Read through entire post
   - Check all images and links
   - Verify formatting

9. **Confirm before publishing**
   - Describe post to user
   - Show settings chosen
   - Ask for explicit permission to publish

10. **Publish and verify**
    - Click publish button
    - Wait for confirmation
    - Capture post URL
    - Visit live post to verify

11. **Report results**
    - Confirm successful publishing
    - Provide post URL
    - Note subscriber email status
    - Report any issues

## Best Practices

### Content Preparation
- **Write offline first**: Prepare content in your preferred editor
- **Format beforehand**: Use markdown for easier transfer
- **Test images**: Ensure images are optimized and load quickly
- **Proofread**: Check spelling and grammar before posting

### Automation Strategy
- **Save frequently**: Use draft save to avoid losing work
- **Verify each step**: Confirm successful completion before proceeding
- **Handle errors gracefully**: Don't force actions if elements aren't ready
- **Take screenshots**: Capture evidence of successful posting

### Substack-Specific Tips
- **Title is required**: Can't publish without a title
- **Subtitle is powerful**: Used in email subject lines and previews
- **First few lines matter**: Appear in email preview and RSS
- **Use headers**: Break up long posts with H2/H3 headers
- **Link thoughtfully**: External links work, internal cross-linking is good
- **Image optimization**: Compress images before upload for faster loading

### User Experience
- **Communicate clearly**: Explain each step
- **Ask for confirmation**: Especially before publishing
- **Provide status updates**: Let user know what's happening
- **Preserve content**: Save drafts if anything goes wrong

## Example Playwright Commands

### Navigate to Substack Dashboard
```
Use playwright to navigate to https://[publication-name].substack.com/publish
```

### Click New Post
```
Use playwright to click the button with text "New post"
```

### Enter Title
```
Use playwright to fill the title input field with: [title text]
```

### Enter Body Content
```
Use playwright to type in the ProseMirror editor: [body content]
```

### Upload Cover Image
```
Use playwright to upload file to cover image input: [file path]
```

### Click Publish
```
Use playwright to click the "Publish now" button
```

### Take Screenshot
```
Use playwright to take a screenshot of the published post
```

## Substack Editor Shortcuts

### Text Formatting
- **Bold**: `Cmd/Ctrl + B` or `**text**`
- **Italic**: `Cmd/Ctrl + I` or `*text*`
- **Strikethrough**: `~~text~~`
- **Inline code**: `` `code` ``

### Structure
- **H1**: `# Heading` (avoid - title is H1)
- **H2**: `## Heading`
- **H3**: `### Heading`
- **Bullet list**: Start line with `-`, `*`, or `+`
- **Numbered list**: Start line with `1.`
- **Quote**: Start line with `>`
- **Code block**: Start line with ` ``` `

### Special Elements
- **Link**: `Cmd/Ctrl + K` or `[text](url)`
- **Image**: `/image` command
- **Video**: `/video` command
- **Button**: `/button` command
- **Divider**: `---` on new line

### Editor Commands
Type `/` to see all available slash commands:
- `/image` - Insert image
- `/video` - Embed video
- `/audio` - Embed audio
- `/button` - Add CTA button
- `/tweet` - Embed tweet
- `/youtube` - Embed YouTube video
- And more...

## Troubleshooting Guide

### Issue: Editor not responding
**Symptoms**: Can't type or formatting doesn't apply
**Solutions**:
1. Click directly into editor area
2. Wait a few seconds for editor to initialize
3. Try clicking in middle of editor, not at edges
4. Refresh page and start over if persistent

### Issue: Content disappears
**Symptoms**: Typed content vanishes or doesn't save
**Solutions**:
1. Ensure internet connection is stable
2. Save draft manually before continuing
3. Copy content to clipboard before pasting
4. Check browser console for JavaScript errors

### Issue: Images won't upload
**Symptoms**: Upload fails or images don't display
**Solutions**:
1. Check file size (must be under 10MB)
2. Verify file format (JPG, PNG, GIF, WebP)
3. Try compressing image
4. Upload from different location
5. Check browser permissions for file access

### Issue: Can't publish
**Symptoms**: Publish button grayed out or non-functional
**Solutions**:
1. Ensure title field is filled (required)
2. Wait for all images to finish uploading
3. Check for error messages in UI
4. Save as draft first, then try publishing
5. Refresh and retry

### Issue: Formatting lost
**Symptoms**: Rich text formatting disappears after saving
**Solutions**:
1. Use markdown syntax instead
2. Reapply formatting using shortcuts
3. Check if pasted from source that includes hidden formatting
4. Type directly in editor rather than pasting

### Issue: Subscribers not receiving email
**Symptoms**: Post published but email not sent
**Solutions**:
1. Verify "Send email" was checked in settings
2. Check if post is set to paid-only (excludes free subscribers)
3. Confirm Substack email system status
4. Check if scheduled for future send
5. Manually send from post settings

## Safety and Compliance

### Substack Guidelines
- Content must comply with Substack Content Guidelines
- No spam, harassment, or prohibited content
- Respect intellectual property and copyright
- Disclose sponsored content or affiliations
- Follow applicable laws (GDPR, CAN-SPAM, etc.)

### Automation Best Practices
- Use automation for legitimate personal/business content
- Don't automate mass posting or spam
- Respect rate limits and system resources
- Monitor for any warnings from Substack
- Stop if automation is blocked or flagged

### Subscriber Respect
- Only email subscribers who opted in
- Provide valuable content
- Don't over-email (respect frequency expectations)
- Honor unsubscribe requests immediately
- Protect subscriber data and privacy

## Integration with Other Skills

### Content Creation Workflow

This skill focuses on **posting mechanics**. For content creation, you may want to create additional skills:

**Potential complementary skills:**
- `substack-writing`: Guidelines for newsletter writing style
- `substack-seo`: SEO optimization for Substack posts
- `substack-analytics`: Analyzing post performance

### Example Combined Workflow

```
User: "Write and publish a newsletter about AI trends"

Step 1: Content creation (could use writing skill)
- Research AI trends
- Draft compelling newsletter
- Create engaging title and subtitle
- Select or create cover image

Step 2: Review and approval
- User reviews draft
- Makes any edits
- Approves for publishing

Step 3: Use substack-posting skill
- Launch browser with Playwright
- Navigate to Substack dashboard
- Create new post
- Enter all content
- Configure settings
- Preview
- Publish

Step 4: Distribution (optional)
- Share on social media
- Cross-post to LinkedIn (using linkedin-posting skill)
- Send in dedicated email if not auto-sent
```

## Success Criteria

A successful Substack post automation includes:

- [ ] Browser launched and authenticated
- [ ] New post created in editor
- [ ] Title entered correctly
- [ ] Subtitle entered (if provided)
- [ ] Body content entered with formatting preserved
- [ ] Cover image uploaded successfully (if applicable)
- [ ] Inline images inserted correctly (if applicable)
- [ ] Post settings configured as requested
- [ ] Preview checked and approved
- [ ] Post published successfully (or saved as draft)
- [ ] Post URL captured and provided
- [ ] Email sent to subscribers (if requested)
- [ ] Live post verified

## Advanced Features

### Scheduling Posts
- Set custom publish date in settings
- Schedule for optimal reader times
- Backdate posts if needed

### Using Sections
- Organize posts into themed sections
- Helps readers find related content
- Configure in publication settings first

### Paid Subscriber Content
- Mark posts as paid-only
- Create tiered content strategy
- Use `<!--more-->` tag for paywall placement

### Podcast Posts
- Select "Podcast" post type
- Upload audio file
- Add episode title and description
- Distribute to podcast feeds

### Threads
- Create multi-part series
- Link posts together
- Maintain narrative across posts

## Notes

- Substack's editor interface may update; verify selectors periodically
- Publication settings vary by account type and configuration
- Email deliverability depends on subscriber engagement and Substack infrastructure
- Some features require paid Substack tier
- Browser automation should be used responsibly and not for spam
