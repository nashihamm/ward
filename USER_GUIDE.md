# 👥 Panduan Penggunaan AI Sandbox Orchestrator

## 🚀 Untuk Pengguna Baru

### Instalasi Cepat

```bash
# Install dari PyPI
pip install ward

# Atau install dari GitHub (development version)
pip install git+https://github.com/nashihamm/ward.git
```

### Verifikasi Instalasi

```bash
# Test CLI
ward --help

# Test MCP server
ward-mcp-server --help
```

## 🤖 Integrasi dengan Claude Desktop

### 1. Lokasi File Konfigurasi

**macOS:**
```bash
~/Library/Application Support/Claude/claude_desktop_config.json
```

**Windows:**
```bash
%APPDATA%\Claude\claude_desktop_config.json
```

**Linux:**
```bash
~/.config/Claude/claude_desktop_config.json
```

### 2. Tambahkan Konfigurasi MCP

Edit file `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "ward": {
      "command": "ward-mcp-server",
      "env": {
        "SANDBOX_MAIN_CODEBASE": "/path/to/your/project"
      }
    }
  }
}
```

**Contoh untuk project Python:**
```json
{
  "mcpServers": {
    "ward": {
      "command": "ward-mcp-server", 
      "env": {
        "SANDBOX_MAIN_CODEBASE": "/Users/username/my-python-project",
        "SANDBOX_VALIDATION_MODE": "strict",
        "SANDBOX_AUTONOMY_LEVEL": "validated"
      }
    }
  }
}
```

### 3. Restart Claude Desktop

Setelah menambah konfigurasi, restart Claude Desktop agar MCP server aktif.

### 4. Test Integrasi

Di Claude Desktop, coba perintah:
```
"Please start a new sandbox session to fix the bug in my payment module"
```

Claude akan otomatis menggunakan sandbox untuk semua file operations!

## 💻 Penggunaan CLI

### Workflow Dasar

```bash
# 1. Start session baru
ward start \
  --main-codebase /path/to/project \
  --task "Fix authentication bug" \
  --scope "src/auth/*.py"

# Output: Session ID (contoh: abc123def456)

# 2. Check status session
ward status abc123def456 \
  --main-codebase /path/to/project

# 3. Lihat perubahan
ward diff abc123def456 \
  --main-codebase /path/to/project \
  --format markdown

# 4. Validate changes
ward validate abc123def456 \
  --main-codebase /path/to/project

# 5. Promote ke main codebase (jika validation pass)
ward promote abc123def456 \
  --main-codebase /path/to/project \
  --confirm

# Atau rollback jika ada masalah
ward rollback abc123def456 \
  --main-codebase /path/to/project \
  --confirm
```

### Monitoring Sessions

```bash
# List semua sessions
ward list-sessions \
  --main-codebase /path/to/project

# Generate report
ward report \
  --main-codebase /path/to/project \
  --output project-report.json
```

## ⚙️ Konfigurasi

### Environment Variables

```bash
# Required
export SANDBOX_MAIN_CODEBASE="/path/to/your/project"

# Optional
export SANDBOX_VALIDATION_MODE="strict"  # strict, permissive, audit_only
export SANDBOX_AUTONOMY_LEVEL="validated"  # supervised, validated, autonomous
export SANDBOX_MAX_FILES_PER_SESSION="20"
export SANDBOX_MAX_LINES_CHANGED="1000"
export SANDBOX_SESSION_TIMEOUT_MINUTES="60"
```

### Config File (Optional)

Buat `sandbox_config.yaml`:

```yaml
main_codebase: "/path/to/your/project"
sandbox_base_dir: "/tmp/ward/sandboxes"
logs_dir: "/tmp/ward/logs"

autonomy_level: "validated"  # supervised, validated, autonomous
validation_mode: "strict"    # strict, permissive, audit_only

# Safety limits
max_files_per_session: 20
max_lines_changed: 1000
session_timeout_minutes: 60

# Path restrictions
blocked_paths:
  - ".env"
  - ".env.*"
  - "**/secrets/*"
  - "**/credentials/*"
  - "**/*.pem"
  - "**/*.key"

# Validator configuration
validators:
  syntax:
    enabled: true
  tests:
    enabled: true
    test_command: "pytest"
    timeout: 300
  security:
    enabled: true
    fail_on_warning: false
  scope:
    enabled: true
  lint:
    enabled: false  # Optional
```

Gunakan dengan:
```bash
ward start --config sandbox_config.yaml --task "Fix bug"
```

## 🛡️ Mode Keamanan

### 1. Supervised Mode
```bash
export SANDBOX_AUTONOMY_LEVEL="supervised"
```
- Semua perubahan butuh approval manual
- Cocok untuk project critical
- AI tidak bisa auto-promote

### 2. Validated Mode (Recommended)
```bash
export SANDBOX_AUTONOMY_LEVEL="validated"
```
- Auto-promote jika semua validation pass
- Balance antara safety dan autonomy
- Default mode

### 3. Autonomous Mode
```bash
export SANDBOX_AUTONOMY_LEVEL="autonomous"
```
- AI bekerja sepenuhnya autonomous
- Hanya audit logging
- Untuk development environment

## 🔍 Troubleshooting

### Common Issues

#### 1. MCP Server Tidak Terdeteksi
```bash
# Check environment variable
echo $SANDBOX_MAIN_CODEBASE

# Test manual
SANDBOX_MAIN_CODEBASE=/path/to/project ward-mcp-server
```

#### 2. Permission Errors
```bash
# Check directory permissions
ls -la /path/to/project

# Fix permissions
chmod -R 755 /path/to/project
```

#### 3. Git Worktree Errors
```bash
# Check if directory is git repository
cd /path/to/project && git status

# Initialize git if needed
git init
git add .
git commit -m "Initial commit"
```

#### 4. Validation Failures
```bash
# Check specific validator
ward validate SESSION_ID -m /path/to/project

# Disable problematic validator
export SANDBOX_VALIDATORS_LINT_ENABLED="false"
```

### Debug Mode

```bash
# Enable verbose logging
ward --verbose start -m /path/to/project -t "Debug task"

# Check logs
tail -f /tmp/ward/logs/orchestrator.log
```

## 📚 Use Cases

### 1. Bug Fixing
```bash
ward start \
  -m /path/to/project \
  -t "Fix login authentication bug" \
  --scope "src/auth/*.py" \
  --autonomy validated
```

### 2. Feature Development
```bash
ward start \
  -m /path/to/project \
  -t "Add payment integration" \
  --scope "src/payment/*" \
  --autonomy supervised
```

### 3. Refactoring
```bash
ward start \
  -m /path/to/project \
  -t "Refactor database layer" \
  --scope "src/db/*.py" \
  --autonomy validated
```

### 4. Code Review
```bash
# AI melakukan review dan suggest improvements
ward start \
  -m /path/to/project \
  -t "Code review and optimization" \
  --autonomy supervised
```

## 🎯 Best Practices

### 1. Project Setup
- Selalu gunakan git repository
- Setup proper test suite
- Configure linting tools (ruff, flake8)
- Define clear scope patterns

### 2. Session Management
- Gunakan descriptive task names
- Set appropriate scope restrictions
- Monitor session metrics
- Regular cleanup old sessions

### 3. Safety
- Start dengan supervised mode
- Test validation pipeline
- Review changes sebelum promote
- Backup project sebelum autonomous mode

### 4. Performance
- Limit session scope
- Use git worktree untuk large projects
- Monitor resource usage
- Clean up completed sessions

## 🤝 Community & Support

### Getting Help
- 📖 **Documentation**: README.md dan guides
- 🐛 **Bug Reports**: GitHub Issues
- 💬 **Discussions**: GitHub Discussions
- 📧 **Email**: nashihamm@outlook.com

### Contributing
- Fork repository
- Create feature branch
- Submit pull request
- Follow code style guidelines

### Feedback
Kami sangat menghargai feedback! Silakan:
- ⭐ Star repository jika berguna
- 🐛 Report bugs yang ditemukan
- 💡 Suggest new features
- 📝 Improve documentation

---

**Happy autonomous coding! 🚀**