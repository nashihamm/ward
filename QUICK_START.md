# 🚀 Ward Quick Start Guide

## Installation

**One-line install (recommended):**
```bash
curl -sSL https://raw.githubusercontent.com/nashihamm/ward/main/install.sh | bash
```

**Or download manually:**
```bash
# Download for your platform
wget https://github.com/nashihamm/ward/releases/latest/download/ward-macos-arm64

# Make executable and install
chmod +x ward-macos-arm64
sudo mv ward-macos-arm64 /usr/local/bin/ward

# Verify
ward --version
```

---

## Basic Usage

### 1. Run Any Command Safely

Ward wraps any command in an isolated sandbox:

```bash
# Run tests safely
ward run "npm test"
ward run "pytest tests/"
ward run "go test ./..."

# Run AI agent commands
ward run "claude code 'Fix the authentication bug'"
ward run "python my_agent.py --task 'Refactor for performance'"
```

### 2. Interactive Session Mode

For longer AI coding sessions:

```bash
# Start a session
ward start "Implement user authentication feature"

# Ward creates isolated environment
# Now your AI agent can work safely

# Check what changed
ward status
ward diff

# Preview changes
ward show-changes

# Apply changes to your real codebase
ward approve

# Or reject and try again
ward reject
```

### 3. Emergency Stop

```bash
# Kill any running Ward process
ward kill

# Kill specific session
ward kill <session-id>
```

---

## Using Ward with AI Agents

### With Rovo Dev (This Agent!)

**Option 1: Wrap Rovo Dev Commands**

If you're using Rovo Dev CLI or API:

```bash
# Instead of running Rovo directly:
# rovo-cli run "Fix the bug"

# Wrap it with Ward:
ward run "rovo-cli run 'Fix the bug'"
```

**Option 2: Configure Rovo to Use Ward**

Add Ward as a safety layer in your Rovo configuration. Ward will:
1. Create isolated copy of your codebase
2. Let Rovo make changes safely
3. Show you diff of all changes
4. Wait for your approval

**Example workflow:**
```bash
# Start Ward session
ward start "Fix authentication system"

# In another terminal, or through your IDE:
# Let Rovo Dev work on the task
# Rovo makes changes in the isolated Ward sandbox

# Review changes
ward status
ward diff

# Approve if looks good
ward approve

# Changes now applied to your real codebase!
```

### With Claude CLI

```bash
# Wrap Claude commands
ward run "claude code 'Add comprehensive tests'"

# Or use session mode
ward start "Implement new feature"
# Let Claude work...
ward approve
```

### With Ollama

```bash
ward run "ollama run codellama 'Optimize this function'"
```

### With Custom AI Scripts

```bash
# Your custom Python AI agent
ward run "python my_agent.py --task 'Refactor codebase'"

# Your custom Node.js AI agent
ward run "node ai-agent.js --prompt 'Add error handling'"
```

---

## Configuration

Ward uses Docker by default for isolation. If Docker not available, it falls back to git worktree or file copy.

**Check your setup:**
```bash
ward doctor
```

**Configure isolation mode:**
```bash
# Use Docker (recommended)
ward config set isolation docker

# Use git worktree (if no Docker)
ward config set isolation git

# Use file copy (fallback)
ward config set isolation copy
```

---

## Real-World Examples

### Example 1: Safe Refactoring with AI

```bash
# Start session
ward start "Refactor authentication module"

# Let AI work (e.g., Claude, Rovo Dev, or custom agent)
# AI makes changes in isolated environment

# Review what changed
ward diff

# See files affected
ward status

# Apply if looks good
ward approve

# Your real code now has the refactored auth module!
```

### Example 2: AI-Powered Testing

```bash
# Let AI add tests safely
ward run "claude code 'Add unit tests for UserService class'"

# Review generated tests
ward show-changes

# Approve
ward approve
```

### Example 3: Emergency Recovery

```bash
# AI agent going crazy? Stop it!
ward kill

# All changes are isolated, your real code is safe
# You can start fresh or try different approach
```

---

## Integration with IDEs

### VS Code

Add to your `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Ward: Start Session",
      "type": "shell",
      "command": "ward start '${input:sessionName}'"
    },
    {
      "label": "Ward: Approve Changes",
      "type": "shell",
      "command": "ward approve"
    },
    {
      "label": "Ward: Kill Session",
      "type": "shell",
      "command": "ward kill"
    }
  ],
  "inputs": [
    {
      "id": "sessionName",
      "type": "promptString",
      "description": "Session name"
    }
  ]
}
```

### JetBrains IDEs

Add External Tools:
1. Settings → Tools → External Tools
2. Add "Ward Start", "Ward Approve", "Ward Kill"
3. Use from Tools menu or keyboard shortcuts

---

## How It Works

```
┌─────────────────────────────────────────────┐
│  Your Real Codebase                         │
│  /project/                                  │
└─────────────────────────────────────────────┘
                    │
                    │ ward start
                    ▼
┌─────────────────────────────────────────────┐
│  Isolated Sandbox                           │
│  /tmp/ward/session-123/                     │
│                                             │
│  AI Agent works here safely                 │
│  ├── Changes files                          │
│  ├── Creates tests                          │
│  └── Refactors code                         │
└─────────────────────────────────────────────┘
                    │
                    │ ward approve
                    ▼
┌─────────────────────────────────────────────┐
│  Your Real Codebase (updated!)              │
│  /project/                                  │
│                                             │
│  Changes applied safely after review        │
└─────────────────────────────────────────────┘
```

**Key Points:**
- AI never touches your real code directly
- All changes happen in isolated sandbox
- You review before applying
- Emergency stop available anytime
- Works with ANY AI agent or tool

---

## Common Patterns

### Pattern 1: One-Shot Commands

Quick, safe execution:
```bash
ward run "command"
```

### Pattern 2: Interactive Session

Longer AI coding sessions:
```bash
ward start "task"
# AI works...
ward approve
```

### Pattern 3: Iterative Development

Try, review, iterate:
```bash
ward start "feature"
# AI attempt 1
ward diff
ward reject  # Not quite right

# AI attempt 2
ward diff
ward approve  # Perfect!
```

---

## Troubleshooting

### Ward command not found

```bash
# Check installation
which ward

# Reinstall
curl -sSL https://raw.githubusercontent.com/nashihamm/ward/main/install.sh | bash
```

### Docker not available

Ward will auto-fallback to git worktree or file copy. Check:
```bash
ward doctor
```

### Session stuck

```bash
ward kill
ward cleanup
```

---

## Tips & Best Practices

1. **Always review diffs** before approving
2. **Use descriptive session names**
3. **Kill sessions when done** to free resources
4. **Use ward with version control** (git) for extra safety
5. **Test in ward first** before running in production

---

## Getting Help

```bash
# View all commands
ward --help

# View specific command help
ward start --help
ward run --help

# Check system status
ward doctor

# View active sessions
ward list
```

---

## Next Steps

1. ✅ Install Ward
2. ✅ Try `ward run "echo Hello"`
3. ✅ Start a real session: `ward start "My first AI task"`
4. ✅ Integrate with your AI agent
5. ✅ Share your experience!

---

**Need more help?**
- GitHub Issues: https://github.com/nashihamm/ward/issues
- Discussions: https://github.com/nashihamm/ward/discussions
- Documentation: https://github.com/nashihamm/ward

**Happy safe coding! 🚀**
