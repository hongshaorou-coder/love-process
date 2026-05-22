@echo off
chcp 65001 >nul
echo ============================================
echo    HeartQuotes Windows 打包程序
echo ============================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请先安装 Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [1/3] 创建虚拟环境...
if not exist ".venv" (
    python -m venv .venv
    if errorlevel 1 (
        echo [错误] 创建虚拟环境失败
        pause
        exit /b 1
    )
)

call .venv\Scripts\activate.bat

echo.
echo [2/3] 安装依赖 (PySide6 + PyInstaller)...
pip install -q PySide6 pyinstaller
if errorlevel 1 (
    echo [错误] 安装依赖失败
    pause
    exit /b 1
)

echo.
echo [3/3] 打包为 Windows 可执行文件...
echo.

REM Clean previous build
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "HeartQuotes.spec" del /q "HeartQuotes.spec"

pyinstaller --onefile --windowed --name="HeartQuotes" heart_quotes.py

if exist "dist\HeartQuotes.exe" (
    echo.
    echo ============================================
    echo    打包成功！
    echo ============================================
    echo.
    echo 可执行文件位置:
    echo   dist\HeartQuotes.exe
    echo.
    echo 双击即可运行，或命令行传参:
    echo   HeartQuotes.exe          (默认30个窗口)
    echo   HeartQuotes.exe 20       (20个窗口)
    echo   HeartQuotes.exe --auto-close (自动关闭)
    echo.
    echo 将 dist\HeartQuotes.exe 发送给别人即可！
    echo.
    dir dist\HeartQuotes.exe
    echo.
) else (
    echo.
    echo [错误] 打包失败，未找到 dist\HeartQuotes.exe
    echo.
)

pause
