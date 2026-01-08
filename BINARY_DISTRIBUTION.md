# Ward Binary Distribution Guide

## Overview

Ward is now available as standalone binaries for **all developers** - no Python installation required!

## Why Standalone Binaries?

### The Problem with Python-Only Distribution

```bash
pip install ward-ai  # ❌ Requires Python + pip
                     # ❌ Virtual environment complexity
                     # ❌ Excludes 70% of developers (JS, Go, Rust, etc.)
```

### The Solution: Universal Binaries

```bash
curl -sSL https://raw.githubusercontent.com/nashihamm/ward/main/install.sh | bash
# ✅ No Python needed
# ✅ Works for ALL developers
# ✅ Single command install
```

## Distribution Strategy

### Target Audience

| Language | Pain Point | Solution |
|----------|-----------|----------|
| **JavaScript/TypeScript** | "I don't have Python" | Standalone binary |
| **Go** | "I don't want Python deps" | Standalone binary |
| **Rust** | "Native tools only" | Standalone binary |
| **Python** | "pip install is fine" | Both methods work |
| **Java/C++/C#** | "Cross-language tool needed" | Standalone binary |

### Installation Methods

#### 1. **Standalone Binary (Recommended for most)**

**Pros:**
- ✅ No Python required
- ✅ Single command install
- ✅ Works for all languages
- ✅ 22MB download (one-time)
- ✅ Faster startup

**Cons:**
- ⚠️ Larger download size
- ⚠️ Platform-specific builds needed

**Target Users:** 90% of developers

```bash
# Universal installer
curl -sSL https://raw.githubusercontent.com/nashihamm/ward/main/install.sh | bash

# Or manual
wget https://github.com/nashihamm/ward/releases/latest/download/ward-macos-arm64
chmod +x ward-macos-arm64
sudo mv ward-macos-arm64 /usr/local/bin/ward
```

#### 2. **Python Package**

**Pros:**
- ✅ Familiar to Python devs
- ✅ Smaller download
- ✅ Python API access
- ✅ Easy to contribute

**Cons:**
- ⚠️ Requires Python 3.10+
- ⚠️ Virtual environment recommended

**Target Users:** Python developers, contributors

```bash
pip install ward-ai
```

## Build Process

### Local Build

```bash
# Install dependencies
source venv/bin/activate
pip install pyinstaller
pip install -e .

# Build binary
pyinstaller ward.spec --clean

# Test
./dist/ward --help
./dist/ward run "echo 'Hello World'"
```

### Automated Builds (GitHub Actions)

Triggered on:
- Git tags: `git tag v0.1.0 && git push --tags`
- Manual: GitHub Actions → "Build and Release Binaries" → Run workflow

Produces:
- `ward-macos-x86_64` (Intel Mac)
- `ward-macos-arm64` (Apple Silicon)
- `ward-linux-x86_64` (Linux Intel/AMD)
- `ward-linux-arm64` (Linux ARM)

## Release Checklist

### Pre-Release

- [ ] Update version in `pyproject.toml`
- [ ] Update version in `ward/__init__.py`
- [ ] Update CHANGELOG
- [ ] Test on clean systems
- [ ] Build binaries locally
- [ ] Test binaries

### Release

```bash
# Tag and push
git tag v0.1.1
git push origin v0.1.1

# GitHub Actions automatically:
# 1. Builds all platform binaries
# 2. Creates GitHub Release
# 3. Uploads binaries + checksums
```

### Post-Release

- [ ] Test install script: `curl -sSL ... | bash`
- [ ] Verify binary downloads work
- [ ] Update README badges if needed
- [ ] Announce on social media
- [ ] Update PyPI if needed: `twine upload dist/*`

## File Structure

```
ward/
├── ward.spec                      # PyInstaller configuration
├── ward_entry.py                  # Binary entry point
├── install.sh                     # Universal installer script
├── .github/workflows/
│   └── build-binaries.yml        # Auto-build workflow
└── dist/
    └── ward                       # Built binary (gitignored)
```

## Technical Details

### Binary Size

```bash
-rwxr-xr-x  22M  ward-macos-arm64
```

**Breakdown:**
- Python runtime: ~10MB
- Dependencies: ~10MB
- Ward code: ~2MB

### Included Dependencies

All dependencies are bundled:
- `mcp` - MCP protocol
- `pydantic` - Validation
- `rich` - Terminal UI
- `click` - CLI framework
- `structlog` - Logging
- `aiofiles` - Async file I/O
- `gitpython` - Git operations
- `watchdog` - File monitoring
- `psutil` - Process management

### Startup Time

```bash
# Binary
time ward --help  # ~0.2s

# Python
time python -m ward --help  # ~0.5s
```

Binary is 2x faster due to pre-compiled code.

## User Experience Flow

### JavaScript Developer (No Python)

```bash
# Install (one command)
curl -sSL https://raw.githubusercontent.com/nashihamm/ward/main/install.sh | bash

# Use immediately
ward run "npm test"
ward run "npm run build"
ward run "claude code 'Fix bug'"

# ✅ Never needs to know Python exists
```

### Python Developer

```bash
# Option 1: Binary (still works)
curl -sSL https://raw.githubusercontent.com/nashihamm/ward/main/install.sh | bash

# Option 2: pip (preferred for contributing)
pip install ward-ai

# Option 3: Development
git clone https://github.com/nashihamm/ward
pip install -e .
```

## Marketing Positioning

### Key Messages

1. **"No Python Required"**
   - Ward protects ANY developer's workflow
   - One install script for all languages

2. **"Universal AI Safety"**
   - Not just for Claude
   - Not just for Python devs
   - Works with everything

3. **"Production Ready"**
   - Standalone binaries
   - Professional installation
   - Enterprise support ready

### Competitive Advantage

| Competitor | Limitation | Ward Advantage |
|------------|-----------|----------------|
| **Anthropic Sandbox** | Mac/Linux only | Cross-platform |
| **Anthropic Sandbox** | Claude only | Any AI agent |
| **Python tools** | Requires Python | Standalone binary |
| **Docker tools** | Docker required | Fallback modes |

## Future Enhancements

### Short Term (v0.2.0)

- [ ] Windows binaries (PyInstaller on Windows)
- [ ] NPM package wrapper for JS devs
- [ ] Homebrew formula
- [ ] APT repository

### Medium Term (v0.3.0)

- [ ] Auto-update mechanism
- [ ] Smaller binary size (strip unused deps)
- [ ] ARM64 optimization
- [ ] Code signing for macOS

### Long Term (v1.0.0)

- [ ] Native binary (Go/Rust rewrite?)
- [ ] Plugin system for binary
- [ ] Cloud-hosted binaries CDN
- [ ] Enterprise license keys

## Support Matrix

| Platform | Architecture | Binary | pip install | Status |
|----------|-------------|--------|-------------|--------|
| macOS | x86_64 | ✅ | ✅ | Stable |
| macOS | ARM64 | ✅ | ✅ | Stable |
| Linux | x86_64 | ✅ | ✅ | Stable |
| Linux | ARM64 | ✅ | ✅ | Stable |
| Windows | x86_64 | 🚧 | ✅ | Planned v0.2.0 |
| Windows | ARM64 | 🚧 | ✅ | Planned v0.3.0 |

## Maintenance

### Updating Dependencies

```bash
# Update pip dependencies
pip install -U package-name

# Rebuild binary
pyinstaller ward.spec --clean

# Test thoroughly
./dist/ward run "pytest tests/"
```

### Debugging Build Issues

```bash
# Verbose build
pyinstaller ward.spec --clean --log-level DEBUG

# Check missing imports
./dist/ward --help  # Look for ModuleNotFoundError

# Add to hiddenimports in ward.spec if needed
```

## Conclusion

Standalone binaries make Ward accessible to **all developers**, not just Python developers. This dramatically increases our potential user base and positions Ward as the true "Universal AI Safety Layer."

**Key Metric:** From 30% addressable market (Python devs) to 100% (all devs).
