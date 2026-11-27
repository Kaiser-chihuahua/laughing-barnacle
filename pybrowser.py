#!/bin/bash
# Double-click this file to start PyBrowser (Mac).
# First run: it sets up the browser engine (needs internet, about a minute or two).

cd "$(dirname "$0")" || exit 1

APP_HOME="$HOME/Library/Application Support/PyBrowser"
VENV="$APP_HOME/venv"
VPY="$VENV/bin/python"

pause_and_exit() {
    echo
    read -r -p "Press Return to close this window. " _
    exit 1
}

# Prints the path of a Python 3.10+ if there is one.
find_python() {
    for c in python3.14 python3.13 python3.12 python3.11 python3.10 python3; do
        p="$(command -v "$c" 2>/dev/null)"
        [ -z "$p" ] && continue
        [ "$p" = "/usr/bin/python3" ] && continue  # Apple's built-in one is too old and can pop up an installer
        if "$p" -c "import sys; assert sys.version_info >= (3, 10)" >/dev/null 2>&1; then
            echo "$p"
            return 0
        fi
    done
    return 1
}

# Already set up? Then just open the browser.
if ! "$VPY" -c "import PyQt6.QtWebEngineWidgets" >/dev/null 2>&1; then
    PY="$(find_python)"
    if [ -z "$PY" ]; then
        echo "PyBrowser needs Python 3.10 or newer, and this Mac doesn't have it yet."
        echo
        echo "  1. Download it from https://www.python.org/downloads/"
        echo "  2. Install it, then double-click this file again."
        pause_and_exit
    fi

    echo "First run: setting up the browser engine."
    echo "It downloads about 250 MB, so it can take a few minutes."
    echo
    mkdir -p "$APP_HOME"
    if [ ! -x "$VPY" ]; then
        "$PY" -m venv "$VENV" || { echo "Couldn't create the private Python folder."; pause_and_exit; }
    fi
    "$VPY" -m pip install PyQt6 PyQt6-WebEngine || {
        echo
        echo "Setup didn't finish. Check your internet connection, then double-click this file to try again."
        pause_and_exit
    }
fi

nohup "$VPY" pybrowser.py >/dev/null 2>&1 &
exit 0
