# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(['installer.py'],
             pathex=['C:\\Users\\arita\\Programacion\\Fondo'],
             binaries=[],
             datas=[("Navidad.avi","./Resources"),("Navidad_SCSV.scr","./exe")],
             hiddenimports=[],
             hookspath=[],
             runtime_hooks=[],
             excludes=["PyQt5","matplotlib","sqlite3","jedi","unicodedata","win32clipboard","win32evtlog","win32pdh","win32security","win32trace","win32ui","tk"],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)
pyz = PYZ(a.pure, a.zipped_data,
             cipher=block_cipher)
exe = EXE(pyz,
          a.scripts,
          a.binaries,
          a.zipfiles,
          a.datas,
          [],
          name='installer',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          upx_exclude=[],
          runtime_tmpdir=None,
          console=True,
          icon = "arbol.ico" )
