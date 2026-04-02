#!/bin/bash
# ─────────────────────────────────────────────────────────────
#  Mini ChatGPT CLI - Ultimate Edition
#  Install Script for Linux & macOS
# ─────────────────────────────────────────────────────────────

set -e

GREEN='\033[0;32m'
CYAN='\033[0;36m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${CYAN}"
echo "╔══════════════════════════════════════════════════════╗"
echo "║    🤖  Mini ChatGPT CLI - Ultimate Edition           ║"
echo "║                   Installer                          ║"
echo "╚══════════════════════════════════════════════════════╝"
echo -e "${NC}"

# ── Check Python ──────────────────────────────────────────────
if ! command -v python3 &>/dev/null; then
    echo -e "${RED}❌ Python 3 is not installed.${NC}"
    echo -e "${YELLOW}👉 Install from: https://www.python.org/downloads/${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
PYTHON_MAJOR=$(python3 -c "import sys; print(sys.version_info.major)")
PYTHON_MINOR=$(python3 -c "import sys; print(sys.version_info.minor)")

if [ "$PYTHON_MAJOR" -lt 3 ] || { [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 8 ]; }; then
    echo -e "${RED}❌ Python 3.8+ required. Found: ${PYTHON_VERSION}${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python ${PYTHON_VERSION} found${NC}"

# ── Install system audio dependencies ────────────────────────
OS=$(uname -s)
echo -e "\n${CYAN}🔊 Installing system audio dependencies...${NC}"

if [ "$OS" = "Linux" ]; then
    if command -v apt-get &>/dev/null; then
        sudo apt-get install -y portaudio19-dev python3-pyaudio espeak libespeak1 -q 2>/dev/null || \
            echo -e "${YELLOW}⚠️  Could not install audio deps (sudo required). Voice features may be limited.${NC}"
    elif command -v dnf &>/dev/null; then
        sudo dnf install -y portaudio-devel espeak -q 2>/dev/null || \
            echo -e "${YELLOW}⚠️  Could not install audio deps. Voice features may be limited.${NC}"
    elif command -v pacman &>/dev/null; then
        sudo pacman -S --noconfirm portaudio espeak 2>/dev/null || \
            echo -e "${YELLOW}⚠️  Could not install audio deps. Voice features may be limited.${NC}"
    fi
elif [ "$OS" = "Darwin" ]; then
    if command -v brew &>/dev/null; then
        brew install portaudio 2>/dev/null || \
            echo -e "${YELLOW}⚠️  Could not install portaudio. Install Homebrew: https://brew.sh${NC}"
    else
        echo -e "${YELLOW}⚠️  Homebrew not found. Install it for full voice support: https://brew.sh${NC}"
    fi
fi

# ── Virtual environment ───────────────────────────────────────
echo -e "\n${CYAN}📦 Setting up virtual environment...${NC}"
python3 -m venv venv
source venv/bin/activate
echo -e "${GREEN}✅ Virtual environment created${NC}"

# ── Install dependencies ──────────────────────────────────────
echo -e "\n${CYAN}📥 Installing Python dependencies...${NC}"
pip install --upgrade pip -q
pip install -r requirements.txt -q

echo -e "${GREEN}✅ All dependencies installed!${NC}"

# ── Permissions ───────────────────────────────────────────────
chmod +x chat.py run.sh

# ── Create .env if not exists ─────────────────────────────────
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo -e "\n${YELLOW}🔑 .env file created. Add your OpenAI API key:${NC}"
    echo -e "   ${CYAN}nano .env${NC}"
fi

echo -e "\n${GREEN}╔══════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║   ✅  Installation Complete!                          ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════════╝${NC}"
echo -e "\n${YELLOW}👉 Features installed:${NC}"
echo -e "   ${GREEN}✅ Core Chat          ✅ Web Search${NC}"
echo -e "   ${GREEN}✅ File Q&A           ✅ Data Analysis${NC}"
echo -e "   ${GREEN}✅ Image Analysis     ✅ Voice I/O${NC}"
echo -e "\n${YELLOW}👉 To start:${NC}"
echo -e "   ${CYAN}./run.sh${NC}   or   ${CYAN}python3 chat.py${NC}\n"