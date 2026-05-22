#!/usr/bin/env bash
# Build script for cross-platform packaging

set -e

echo "=== Love Quote Windows - Build Script ==="

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Setup virtual environment if not exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q PySide6 pyinstaller

# Detect OS
OS_TYPE="$(uname -s)"

if [[ "$OS_TYPE" == "Darwin" ]]; then
    echo "Building for macOS..."
    pyinstaller --onefile --windowed --name="LoveQuotes" main.py
    
    echo ""
    echo "Build complete! Executable located at:"
    echo "  dist/LoveQuotes.app"
    echo ""
    echo "To run directly:"
    echo "  python main.py [window_count]"
    
elif [[ "$OS_TYPE" == "Linux" ]]; then
    echo "Building for Linux..."
    pyinstaller --onefile --windowed --name="LoveQuotes" main.py
    
    echo ""
    echo "Build complete! Executable located at:"
    echo "  dist/LoveQuotes"
    
elif [[ "$OS_TYPE" == MINGW* ]] || [[ "$OS_TYPE" == CYGWIN* ]] || [[ "$OS_TYPE" == MSYS* ]]; then
    echo "Building for Windows..."
    pyinstaller --onefile --windowed --name="LoveQuotes" main.py
    
    echo ""
    echo "Build complete! Executable located at:"
    echo "  dist\LoveQuotes.exe"
    
else
    echo "Unknown OS: $OS_TYPE"
    echo "Attempting generic build..."
    pyinstaller --onefile --windowed --name="LoveQuotes" main.py
fi

echo ""
echo "Done!"
