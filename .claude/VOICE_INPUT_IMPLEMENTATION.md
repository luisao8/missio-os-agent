# Voice Input Implementation for Claude Code

## Ultra-Thinking Analysis

After deep investigation of Claude Code's architecture, OpenAI Whisper capabilities, and audio recording tools, here's a comprehensive plan to add voice support to Claude Code.

---

## Architecture Overview

### The Challenge
Claude Code slash commands are **file-based templates** that execute when called. They can't handle interactive "record-until-keypress" workflows directly within the REPL. However, we can work around this using a combination of:

1. **Custom Slash Command** - Entry point that triggers the voice workflow
2. **External Script** - Handles audio recording + transcription
3. **Whisper Integration** - Transcribes audio to text
4. **Result Injection** - Returns transcribed text to Claude Code

### The Solution: Three Approaches

---

## Approach 1: Interactive Script with `/voice` Command (Recommended)

### How It Works
1. User types `/voice` in Claude Code
2. Script launches and prompts user to speak
3. User presses Enter when done speaking
4. Script transcribes audio with Whisper
5. Transcribed text is returned as the prompt

### Architecture

```
User → /voice → voice_input.sh → ffmpeg (record) → whisper (transcribe) → text → Claude
```

### Implementation

#### Step 1: Install Dependencies

```bash
# Install Whisper
pip install -U openai-whisper

# Install sox for audio recording (optional, ffmpeg can do this)
brew install sox

# Verify ffmpeg is installed (already on your system)
which ffmpeg
```

#### Step 2: Create Voice Input Script

Create `.claude/scripts/voice_input.sh`:

```bash
#!/bin/bash
# Voice Input Script for Claude Code
# Records audio until Enter is pressed, then transcribes with Whisper

set -e

# Configuration
TEMP_DIR="${TMPDIR:-/tmp}"
AUDIO_FILE="$TEMP_DIR/claude_voice_$(date +%s).wav"
MODEL="${WHISPER_MODEL:-turbo}"  # turbo, base, small, medium, large

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}🎤 Voice Input Mode${NC}"
echo -e "${GREEN}Press Enter to start recording...${NC}"
read -r

echo -e "${GREEN}🔴 Recording... Press Ctrl+C when done speaking${NC}"

# Start recording in background
# Using ffmpeg to record from default microphone
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    ffmpeg -f avfoundation -i ":0" -t 30 "$AUDIO_FILE" 2>/dev/null &
else
    # Linux
    ffmpeg -f alsa -i default -t 30 "$AUDIO_FILE" 2>/dev/null &
fi

RECORD_PID=$!

# Function to stop recording
stop_recording() {
    kill -INT $RECORD_PID 2>/dev/null || true
    wait $RECORD_PID 2>/dev/null || true
    echo -e "\n${GREEN}⏹️  Recording stopped${NC}"
}

# Trap Ctrl+C to stop recording
trap stop_recording INT

# Wait for recording to finish (or be interrupted)
wait $RECORD_PID 2>/dev/null || true

echo -e "${BLUE}🔄 Transcribing...${NC}"

# Transcribe with Whisper
TRANSCRIPTION=$(whisper "$AUDIO_FILE" --model "$MODEL" --output_format txt --output_dir "$TEMP_DIR" 2>/dev/null)

# Extract just the text from Whisper output
TEXT=$(cat "${AUDIO_FILE%.wav}.txt" 2>/dev/null || echo "$TRANSCRIPTION")

# Clean up
rm -f "$AUDIO_FILE" "${AUDIO_FILE%.wav}.txt" 2>/dev/null

# Output the transcribed text
if [ -z "$TEXT" ]; then
    echo -e "${RED}❌ No speech detected${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Transcribed:${NC}"
echo "$TEXT"

# Return the text for Claude to process
echo ""
echo "$TEXT"
```

#### Step 3: Create Slash Command

Create `.claude/commands/voice.md`:

```markdown
---
description: Record voice input and transcribe with Whisper
allowed-tools: Bash(.claude/scripts/voice_input.sh:*)
---

# Voice Input

Please run the voice input script and process the transcribed text:

!`.claude/scripts/voice_input.sh`

Process the above transcribed text as if the user typed it directly.
```

#### Step 4: Make Script Executable

```bash
chmod +x .claude/scripts/voice_input.sh
```

#### Step 5: Usage

In Claude Code:
```
> /voice
🎤 Voice Input Mode
Press Enter to start recording...
🔴 Recording... Press Ctrl+C when done speaking
⏹️  Recording stopped
🔄 Transcribing...
✅ Transcribed:
Show me the git status and explain what files have changed
```

Claude then receives: "Show me the git status and explain what files have changed"

---

## Approach 2: Continuous Recording with Timer

### Alternative: Fixed Duration Recording

Modify the script to record for a fixed duration (e.g., 10 seconds):

```bash
#!/bin/bash
DURATION=10  # seconds

echo "🎤 Recording for $DURATION seconds..."

if [[ "$OSTYPE" == "darwin"* ]]; then
    ffmpeg -f avfoundation -i ":0" -t $DURATION "$AUDIO_FILE" 2>/dev/null
else
    ffmpeg -f alsa -i default -t $DURATION "$AUDIO_FILE" 2>/dev/null
fi

# Then transcribe as before...
```

This is simpler but less flexible.

---

## Approach 3: Python-Based Implementation with Better UX

### Enhanced Script with Progress Indicator

Create `.claude/scripts/voice_input.py`:

```python
#!/usr/bin/env python3
"""
Voice Input for Claude Code
Records audio and transcribes with OpenAI Whisper
"""

import os
import sys
import tempfile
import subprocess
import signal
from datetime import datetime
from pathlib import Path

try:
    import whisper
except ImportError:
    print("❌ Whisper not installed. Run: pip install -U openai-whisper")
    sys.exit(1)

# Configuration
WHISPER_MODEL = os.environ.get("WHISPER_MODEL", "turbo")
MAX_DURATION = 30  # seconds

class VoiceRecorder:
    def __init__(self):
        self.temp_dir = Path(tempfile.gettempdir())
        self.audio_file = self.temp_dir / f"claude_voice_{datetime.now().timestamp()}.wav"
        self.recording_process = None
        self.model = None

    def load_model(self):
        """Load Whisper model (cached after first load)"""
        if self.model is None:
            print(f"🔄 Loading Whisper {WHISPER_MODEL} model...", file=sys.stderr)
            self.model = whisper.load_model(WHISPER_MODEL)
        return self.model

    def record_audio(self):
        """Record audio from microphone"""
        print("🎤 Voice Input Mode", file=sys.stderr)
        print("Press Enter to start recording...", file=sys.stderr)
        input()

        print(f"🔴 Recording (max {MAX_DURATION}s)... Press Ctrl+C when done", file=sys.stderr)

        # Detect platform and choose audio input
        if sys.platform == "darwin":
            # macOS
            cmd = [
                "ffmpeg", "-f", "avfoundation", "-i", ":0",
                "-t", str(MAX_DURATION), "-ar", "16000",
                str(self.audio_file)
            ]
        else:
            # Linux
            cmd = [
                "ffmpeg", "-f", "alsa", "-i", "default",
                "-t", str(MAX_DURATION), "-ar", "16000",
                str(self.audio_file)
            ]

        # Start recording
        self.recording_process = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        # Setup signal handler for Ctrl+C
        def stop_recording(sig, frame):
            if self.recording_process:
                self.recording_process.terminate()
                self.recording_process.wait()
            print("\n⏹️  Recording stopped", file=sys.stderr)

        signal.signal(signal.SIGINT, stop_recording)

        # Wait for recording to finish
        try:
            self.recording_process.wait()
        except KeyboardInterrupt:
            pass

        return self.audio_file

    def transcribe(self):
        """Transcribe recorded audio"""
        if not self.audio_file.exists():
            print("❌ No audio recorded", file=sys.stderr)
            return None

        print("🔄 Transcribing...", file=sys.stderr)

        model = self.load_model()
        result = model.transcribe(str(self.audio_file))

        text = result["text"].strip()

        # Clean up
        self.audio_file.unlink(missing_ok=True)

        if not text:
            print("❌ No speech detected", file=sys.stderr)
            return None

        print(f"✅ Transcribed: {text[:50]}...", file=sys.stderr)
        return text

    def run(self):
        """Main execution flow"""
        try:
            self.record_audio()
            text = self.transcribe()

            if text:
                # Output transcribed text (this goes to Claude)
                print(text)
                return 0
            else:
                return 1

        except Exception as e:
            print(f"❌ Error: {e}", file=sys.stderr)
            return 1

if __name__ == "__main__":
    recorder = VoiceRecorder()
    sys.exit(recorder.run())
```

Make executable:
```bash
chmod +x .claude/scripts/voice_input.py
```

Update `.claude/commands/voice.md`:
```markdown
---
description: Record voice input and transcribe with Whisper
allowed-tools: Bash(.claude/scripts/voice_input.py:*)
---

# Voice Input

!`.claude/scripts/voice_input.py`

Process the above transcribed text as the user's request.
```

---

## Configuration Options

### Environment Variables

Add to your `~/.zshrc` or `~/.bashrc`:

```bash
# Whisper model selection
# Options: tiny, base, small, medium, large, turbo
export WHISPER_MODEL="turbo"  # Fast and accurate for English

# For multilingual support, use:
# export WHISPER_MODEL="medium"
```

### Model Comparison

| Model | Speed | Accuracy | Use Case |
|-------|-------|----------|----------|
| `tiny` | Fastest | Lower | Quick testing |
| `base` | Fast | Good | General use |
| `small` | Medium | Better | Balanced |
| `medium` | Slow | Best | Multilingual |
| `large` | Slowest | Best | Maximum quality |
| `turbo` | Very Fast | Excellent | **Recommended for English** |

---

## Advanced Features

### Feature 1: Language Detection

Modify the Python script to detect language:

```python
result = model.transcribe(str(self.audio_file), language=None)
detected_language = result.get("language", "unknown")
print(f"🌍 Detected language: {detected_language}", file=sys.stderr)
```

### Feature 2: Multi-Turn Voice Conversations

Create `.claude/commands/voice-chat.md`:

```markdown
---
description: Start voice chat mode (multiple voice inputs)
---

# Voice Chat Mode

You are now in voice chat mode. The user will provide multiple voice inputs.
After each voice transcription, respond naturally and wait for the next voice input.

The user will say "stop" or "exit" to end voice chat mode.
```

### Feature 3: Whisper API (Cloud-Based)

Alternative: Use OpenAI's Whisper API instead of local model:

```python
import openai
from pathlib import Path

def transcribe_with_api(audio_file: Path, api_key: str):
    """Use OpenAI Whisper API for transcription"""
    openai.api_key = api_key

    with open(audio_file, "rb") as f:
        transcript = openai.Audio.transcribe(
            model="whisper-1",
            file=f,
            language="en"  # or None for auto-detect
        )

    return transcript["text"]
```

Pros:
- No model download (saves ~1-3GB disk space)
- Faster transcription (cloud processing)
- Always latest model

Cons:
- Requires API key and internet
- Costs money (but very cheap: $0.006 per minute)
- Privacy concerns (audio sent to OpenAI)

---

## Installation Guide

### Complete Setup Steps

```bash
# 1. Install Whisper
pip install -U openai-whisper

# 2. Create scripts directory
mkdir -p .claude/scripts

# 3. Create voice input script (choose Python or Bash version)
# Copy script content from above

# 4. Make executable
chmod +x .claude/scripts/voice_input.py

# 5. Create slash command
mkdir -p .claude/commands
# Copy voice.md content from above

# 6. Test installation
python3 .claude/scripts/voice_input.py

# 7. Test in Claude Code
# Restart Claude Code and type: /voice
```

---

## Troubleshooting

### Issue: "ffmpeg: command not found"
```bash
# macOS
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

### Issue: "No audio input detected"
```bash
# macOS: Check microphone permissions
# System Preferences → Security & Privacy → Microphone

# Linux: Test microphone
arecord -l  # list devices
```

### Issue: "Whisper model download failed"
```bash
# Manually download model
python3 -c "import whisper; whisper.load_model('turbo')"
```

### Issue: "Transcription is empty"
- Speak louder and clearer
- Check microphone is working: `ffmpeg -f avfoundation -list_devices true -i ""`
- Try different Whisper model (medium instead of turbo)

### Issue: "Script doesn't stop recording"
- Make sure you press Ctrl+C (not Enter)
- Check script has proper signal handling

---

## Security & Privacy Considerations

### Local Processing
✅ **Recommended**: Use local Whisper model
- Audio never leaves your machine
- No API keys required
- Works offline
- Free

### Cloud API
⚠️ **Consider carefully**: OpenAI Whisper API
- Audio sent to OpenAI servers
- Requires API key
- Costs money (minimal)
- Faster but privacy trade-off

---

## Alternative: Voice-to-Text at OS Level

### macOS Native Dictation

macOS has built-in dictation that might be simpler:

1. Enable: System Preferences → Keyboard → Dictation → On
2. Shortcut: Press Fn key twice to start dictation
3. Speak, then click Done
4. Text appears where cursor is

This works directly in Claude Code's input without any custom scripts!

### Drawbacks
- Requires internet (uses Apple's servers)
- Less control over transcription
- Can't customize behavior

---

## Recommended Implementation Path

### Phase 1: Basic Setup (Start Here)
1. Install Whisper: `pip install -U openai-whisper`
2. Create Python script (Approach 3)
3. Create `/voice` slash command
4. Test with simple phrases

### Phase 2: Enhancement
1. Add language detection
2. Optimize Whisper model selection
3. Improve error handling
4. Add visual feedback

### Phase 3: Advanced Features
1. Continuous conversation mode
2. Context-aware transcription
3. Custom vocabulary
4. Integration with other tools

---

## Summary

**Best Solution**: Python script (Approach 3) with local Whisper model

**Why?**
- Clean UX with progress indicators
- Full control over recording
- Privacy-focused (local processing)
- Extensible and maintainable
- Works with Claude Code's slash command system

**Trade-offs**:
- Requires Whisper installation (~1-3GB)
- First transcription is slow (model loading)
- Subsequent transcriptions are fast (model cached)

**Quick Start**:
```bash
pip install -U openai-whisper
# Copy Python script and slash command from above
chmod +x .claude/scripts/voice_input.py
# Test: /voice in Claude Code
```

---

**Next Steps**: Would you like me to implement this? I can create all the necessary files and test the voice input system.
