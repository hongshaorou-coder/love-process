# Love Quote Windows - Cross-platform Love Quote Display Program

A cross-platform desktop application that displays love quotes in multiple popup windows. Built with Python + PySide6.

## Features
- Displays multiple windows with different love quotes (30 built-in quotes in Chinese and English)
- Random window positioning with colorful palettes
- Windows pop up sequentially with dramatic effect
- Click any window to close it
- Configurable number of windows via command line argument

## Requirements
- Python 3.8+
- PySide6

## Run

### Quick Run
```bash
# Create virtual environment (first time only)
python3 -m venv .venv
source .venv/bin/activate
pip install PySide6

# Run with default 5 windows
python main.py

# Run with custom number of windows
python main.py 3
```

## Package

### macOS (.app)
```bash
chmod +x build.sh
./build.sh
# Output: dist/LoveQuotes.app
```

### Windows (.exe)
```cmd
build.bat
REM Output: dist\LoveQuotes.exe
```

### Manual Build
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name="LoveQuotes" main.py
```

## Project Structure
```
love-process/
├── main.py          # Main application
├── build.sh         # macOS/Linux build script
├── build.bat        # Windows build script
├── requirements.txt # Python dependencies
└── dist/            # Built executables
```

## Configuration
Edit `main.py` to customize:
- `LOVE_QUOTES` - List of love quotes to display
- `COLOR_PALETTES` - Color schemes for windows
- `WINDOW_COUNT` - Default number of windows
- `WINDOW_WIDTH/HEIGHT` - Window dimensions
