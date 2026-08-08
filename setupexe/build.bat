@echo off
title Xeon-AI Translator - PyInstaller Builder
echo ========================================================
echo        Xeon-AI Translator - Automatic EXE Builder
echo ========================================================
echo.

cd /d "%~dp0\.."

echo [1/3] Converting PNG logo to ICO icon...
python -c "from PIL import Image; img = Image.open(r'images/Icon_xeonTranslater.png'); img.save(r'setupexe/Icon_xeonTranslater.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])"

echo [2/3] Cleaning previous build artifacts...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"

echo [3/3] Compiling application into --onedir EXE with PyInstaller...
python -m PyInstaller --noconfirm setupexe/app.spec

echo.
if exist "dist\Xeon-AI Translator\Xeon-AI Translator.exe" (
    echo ========================================================
    echo SUCCESS! Build completed.
    echo Executable path: dist\Xeon-AI Translator\Xeon-AI Translator.exe
    echo ========================================================
) else (
    echo ========================================================
    echo ERROR: Build failed. Please check log messages above.
    echo ========================================================
)
pause
