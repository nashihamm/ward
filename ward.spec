# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Ward - Universal AI Safety Layer
Builds standalone executable without Python dependency
"""

import sys
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# Collect all ward submodules
hiddenimports = collect_submodules('ward')
hiddenimports += collect_submodules('mcp')
hiddenimports += collect_submodules('pydantic')
hiddenimports += collect_submodules('pydantic_settings')
hiddenimports += collect_submodules('structlog')
hiddenimports += collect_submodules('rich')
hiddenimports += collect_submodules('click')
hiddenimports += collect_submodules('aiofiles')
hiddenimports += collect_submodules('git')
hiddenimports += collect_submodules('watchdog')
hiddenimports += collect_submodules('psutil')
hiddenimports += collect_submodules('typer')
hiddenimports += collect_submodules('httpx')
hiddenimports += collect_submodules('starlette')
hiddenimports += collect_submodules('uvicorn')

# Collect data files
datas = []
datas += collect_data_files('ward', include_py_files=True)
datas += collect_data_files('mcp')

block_cipher = None

a = Analysis(
    ['ward_entry.py'],
    pathex=['.'],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'matplotlib',
        'numpy',
        'pandas',
        'scipy',
        'PIL',
        'tkinter',
        'pytest',
        'setuptools',
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='ward',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
