from setuptools import setup
import sys

APP = ['main.py']
APP_NAME = "Speedrun Calculator"
DATA_FILES = ['icon.png', 'printer.py', 'sumgenerator.py', 'Sum.py', 'TestWindow.py', 'HomeScreen.py', 'ResultScreen.py']

OPTIONS = {
    'argv_emulation': True,
    'iconfile': 'icon.png',
    'packages': ['PyQt5', 'numpy', 'qt_material'],
    'plist': {
        'CFBundleName': APP_NAME,
        'CFBundleDisplayName': APP_NAME,
        'CFBundleGetInfoString': "Abacus Calculation App",
        'CFBundleIdentifier': "com.speedrun.calculator",
        'CFBundleVersion': "0.1.0",
        'CFBundleShortVersionString': "0.1.0",
        'NSHumanReadableCopyright': u"Copyright © 2024, Speedrun Calculator, All Rights Reserved"
    }
}

sys.argv = [sys.argv[0], 'py2app']

setup(
    name=APP_NAME,
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
