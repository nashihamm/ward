#!/usr/bin/env bash
# Ward - Universal AI Safety Layer Installer
# Works on Linux and macOS without Python dependency

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
INSTALL_DIR="${INSTALL_DIR:-/usr/local/bin}"
REPO_OWNER="${REPO_OWNER:-nashihamm}"
REPO_NAME="${REPO_NAME:-ward}"
VERSION="${VERSION:-latest}"

echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║  Ward - Universal AI Safety Layer     ║${NC}"
echo -e "${BLUE}║  Installation Script                   ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
echo ""

# Detect OS and Architecture
detect_platform() {
    local os=$(uname -s)
    local arch=$(uname -m)
    
    case "$os" in
        Linux*)
            OS="linux"
            ;;
        Darwin*)
            OS="macos"
            ;;
        *)
            echo -e "${RED}✗ Unsupported operating system: $os${NC}"
            exit 1
            ;;
    esac
    
    case "$arch" in
        x86_64|amd64)
            ARCH="x86_64"
            ;;
        arm64|aarch64)
            ARCH="arm64"
            ;;
        *)
            echo -e "${RED}✗ Unsupported architecture: $arch${NC}"
            exit 1
            ;;
    esac
    
    echo -e "${GREEN}✓ Detected platform:${NC} $OS-$ARCH"
}

# Check if running with sufficient privileges
check_permissions() {
    if [ ! -w "$INSTALL_DIR" ]; then
        echo -e "${YELLOW}⚠ Installation directory requires sudo privileges${NC}"
        if ! sudo -v; then
            echo -e "${RED}✗ Failed to obtain sudo privileges${NC}"
            exit 1
        fi
        SUDO="sudo"
    else
        SUDO=""
    fi
}

# Download binary from GitHub releases
download_binary() {
    local binary_name="ward-${OS}-${ARCH}"
    
    if [ "$VERSION" = "latest" ]; then
        DOWNLOAD_URL="https://github.com/${REPO_OWNER}/${REPO_NAME}/releases/latest/download/${binary_name}"
    else
        DOWNLOAD_URL="https://github.com/${REPO_OWNER}/${REPO_NAME}/releases/download/${VERSION}/${binary_name}"
    fi
    
    echo -e "${BLUE}→ Downloading Ward binary...${NC}"
    echo -e "  URL: $DOWNLOAD_URL"
    
    local tmp_file=$(mktemp)
    
    if command -v curl >/dev/null 2>&1; then
        if ! curl -fsSL "$DOWNLOAD_URL" -o "$tmp_file"; then
            echo -e "${RED}✗ Download failed${NC}"
            echo -e "${YELLOW}  Note: Binary releases not yet available.${NC}"
            echo -e "${YELLOW}  Please install via: pip install ward-ai${NC}"
            rm -f "$tmp_file"
            exit 1
        fi
    elif command -v wget >/dev/null 2>&1; then
        if ! wget -q "$DOWNLOAD_URL" -O "$tmp_file"; then
            echo -e "${RED}✗ Download failed${NC}"
            echo -e "${YELLOW}  Note: Binary releases not yet available.${NC}"
            echo -e "${YELLOW}  Please install via: pip install ward-ai${NC}"
            rm -f "$tmp_file"
            exit 1
        fi
    else
        echo -e "${RED}✗ Neither curl nor wget found${NC}"
        rm -f "$tmp_file"
        exit 1
    fi
    
    echo -e "${GREEN}✓ Binary downloaded${NC}"
    echo "$tmp_file"
}

# Install binary
install_binary() {
    local tmp_file=$1
    local target="${INSTALL_DIR}/ward"
    
    echo -e "${BLUE}→ Installing Ward to ${INSTALL_DIR}...${NC}"
    
    # Backup existing installation
    if [ -f "$target" ]; then
        echo -e "${YELLOW}  Backing up existing installation...${NC}"
        $SUDO mv "$target" "${target}.backup"
    fi
    
    # Install new binary
    $SUDO mv "$tmp_file" "$target"
    $SUDO chmod +x "$target"
    
    echo -e "${GREEN}✓ Ward installed successfully${NC}"
}

# Verify installation
verify_installation() {
    echo -e "${BLUE}→ Verifying installation...${NC}"
    
    if ! command -v ward >/dev/null 2>&1; then
        echo -e "${RED}✗ Ward not found in PATH${NC}"
        echo -e "${YELLOW}  Please add ${INSTALL_DIR} to your PATH${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✓ Installation verified${NC}"
    echo ""
    echo -e "${GREEN}╔════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║  Ward installed successfully! 🎉       ║${NC}"
    echo -e "${GREEN}╚════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${BLUE}Quick Start:${NC}"
    echo -e "  ${YELLOW}ward run \"your-command\"${NC}     # Run any command safely"
    echo -e "  ${YELLOW}ward start${NC}                   # Start interactive session"
    echo -e "  ${YELLOW}ward status${NC}                  # Check session status"
    echo -e "  ${YELLOW}ward --help${NC}                  # View all commands"
    echo ""
    echo -e "${BLUE}Documentation:${NC}"
    echo -e "  https://github.com/${REPO_OWNER}/${REPO_NAME}"
    echo ""
}

# Main installation flow
main() {
    detect_platform
    check_permissions
    
    local tmp_file=$(download_binary)
    install_binary "$tmp_file"
    verify_installation
}

main "$@"
