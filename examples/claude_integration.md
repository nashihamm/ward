# Claude Desktop Integration with Ward

Ward provides native integration with Claude Desktop through the Model Context Protocol (MCP), giving Claude safe access to execute commands and modify files in your codebase.

## Quick Setup

### 1. Install Ward

```bash
pip install ward-ai
```

### 2. Configure Claude Desktop

Add Ward to your Claude Desktop configuration file:

**Location:**
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

**Configuration:**
```json
{
  "mcpServers": {
    "ward": {
      "command": "ward-mcp-server",
      "env": {
        "WARD_MAIN_CODEBASE": "/path/to/your/project",
        "WARD_AUTONOMY_LEVEL": "validated",
        "WARD_VALIDATION_MODE": "strict"
      }
    }
  }
}
```

### 3. Restart Claude Desktop

After adding the configuration, restart Claude Desktop to load Ward.

## Available Tools

Ward provides these tools to Claude:

### `ward_run`
Execute any command safely in Ward's protected sandbox.

**Example:**
```
Please use ward_run to install the pytest package and run the tests.
```

Claude will execute:
```bash
ward_run command="pip install pytest && pytest tests/" task_description="Install pytest and run tests"
```

### `ward_status`
Check the current session status and validation results.

**Example:**
```
Can you check the Ward status to see if the previous changes passed validation?
```

### `ward_approve`
Approve and apply validated changes to the main codebase.

**Example:**
```
The tests are passing. Please approve the changes using ward_approve.
```

### `ward_start_session`
Start a new protected session for AI work.

**Example:**
```
Please start a new Ward session for implementing user authentication.
```

### `ward_kill`
Emergency stop and cleanup sessions.

**Example:**
```
Something went wrong. Please use ward_kill to clean up all sessions.
```

## Configuration Options

### Environment Variables

- **`WARD_MAIN_CODEBASE`**: Path to your project directory
- **`WARD_AUTONOMY_LEVEL`**: 
  - `supervised`: All changes require manual approval
  - `validated`: Auto-approve if validations pass (recommended)
  - `autonomous`: Full autopilot mode
- **`WARD_VALIDATION_MODE`**:
  - `strict`: All validations must pass
  - `permissive`: Allow some validation failures
  - `audit_only`: Log but don't block changes

### Example Configurations

#### For New Projects (High Safety)
```json
{
  "mcpServers": {
    "ward": {
      "command": "ward-mcp-server",
      "env": {
        "WARD_MAIN_CODEBASE": "/path/to/new/project",
        "WARD_AUTONOMY_LEVEL": "supervised",
        "WARD_VALIDATION_MODE": "strict"
      }
    }
  }
}
```

#### For Mature Projects (Balanced)
```json
{
  "mcpServers": {
    "ward": {
      "command": "ward-mcp-server",
      "env": {
        "WARD_MAIN_CODEBASE": "/path/to/mature/project",
        "WARD_AUTONOMY_LEVEL": "validated",
        "WARD_VALIDATION_MODE": "strict"
      }
    }
  }
}
```

#### For Experimental Work (High Speed)
```json
{
  "mcpServers": {
    "ward": {
      "command": "ward-mcp-server",
      "env": {
        "WARD_MAIN_CODEBASE": "/path/to/experiment",
        "WARD_AUTONOMY_LEVEL": "autonomous",
        "WARD_VALIDATION_MODE": "permissive"
      }
    }
  }
}
```

## Usage Examples

### Basic Development Workflow

1. **Start a session:**
   ```
   Hi Claude! I need to add user authentication to my Flask app. Can you start a Ward session for this task?
   ```

2. **Implement features:**
   ```
   Please create a User model with email and password fields, then add login/logout routes.
   ```
   
   Claude will use `ward_run` to execute commands safely:
   - Create model files
   - Install dependencies
   - Run tests
   - Check code quality

3. **Review and approve:**
   ```
   Can you check the Ward status and approve the changes if everything looks good?
   ```

### Testing and Validation

```
Please run the test suite and fix any failing tests:

1. Use ward_run to execute "pytest tests/ -v"
2. If tests fail, analyze the output and fix the issues
3. Re-run tests until they pass
4. Check ward_status for validation results
5. If all validations pass, use ward_approve to apply changes
```

### Code Quality Improvements

```
Please improve the code quality of my Python project:

1. Run ward_run with "ruff check ." to find linting issues
2. Fix any issues found
3. Run ward_run with "mypy ." for type checking
4. Add type hints where needed
5. Use ward_status to verify all validations pass
6. Approve the changes with ward_approve
```

## Safety Features

### Automatic Validation

Ward automatically validates all changes:

- **Syntax Validation**: Ensures code compiles correctly
- **Test Validation**: Runs your test suite
- **Security Scanning**: Detects potential security issues
- **Scope Validation**: Ensures changes stay within bounds
- **Lint Validation**: Checks code quality standards

### Isolation Methods

Ward uses different isolation methods based on your setup:

- **Git Worktree** (Recommended): Creates isolated git worktrees
- **File Copy**: Copies project to temporary directory
- **Auto-detect**: Chooses best method automatically

### Emergency Controls

- Use `ward_kill` for immediate session termination
- All changes are reversible until approved
- Complete audit trail of all AI actions

## Troubleshooting

### Ward Server Not Starting

1. **Check installation:**
   ```bash
   ward --version
   ward-mcp-server --help
   ```

2. **Verify configuration:**
   - Ensure paths are absolute
   - Check environment variables
   - Validate JSON syntax

3. **Check logs:**
   - Look at Claude Desktop logs
   - Check Ward server output

### Validation Failures

1. **Check ward_status** for detailed error messages
2. **Review validation results** to understand issues
3. **Fix issues manually** or ask Claude to address them
4. **Re-run validations** until they pass

### Performance Issues

1. **Use git worktree isolation** for better performance
2. **Limit scope paths** to reduce validation overhead
3. **Exclude large files** from validation

## Advanced Usage

### Custom Validation Rules

You can extend Ward with custom validators for your project-specific needs.

### Multiple Projects

Configure different Ward instances for different projects:

```json
{
  "mcpServers": {
    "ward-frontend": {
      "command": "ward-mcp-server",
      "env": {
        "WARD_MAIN_CODEBASE": "/path/to/frontend",
        "WARD_AUTONOMY_LEVEL": "validated"
      }
    },
    "ward-backend": {
      "command": "ward-mcp-server", 
      "env": {
        "WARD_MAIN_CODEBASE": "/path/to/backend",
        "WARD_AUTONOMY_LEVEL": "supervised"
      }
    }
  }
}
```

### Integration with CI/CD

Ward can be integrated into your CI/CD pipeline for automated validation and deployment.

---

**Ward makes AI coding safe and productive. Let Claude help you build better software with confidence! 🛡️**