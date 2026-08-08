# -*- mode: python ; coding: utf-8 -*-

import os
from pathlib import Path

block_cipher = None

# Base directory (project root)
base_dir = Path(SPECPATH).resolve().parent

datas = [
    (str(base_dir / "images"), "images"),
    (str(base_dir / "fonts"), "fonts"),
]

hidden_imports = [
    "tkinter",
    "tkinter.ttk",
    "tkinterweb",
    "requests",
    "PIL",
    "sqlite3",
    "threading",
    "datetime",
    "json",
    "webbrowser",
]

a = Analysis(
    [str(base_dir / "main.py")],
    pathex=[str(base_dir)],
    binaries=[],
    datas=datas,
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="Xeon-AI Translator",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(base_dir / "setupexe" / "Icon_xeonTranslater.ico"),
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="Xeon-AI Translator",
)
