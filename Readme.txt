PyBrowser
=========

A small web browser that runs as its own app.


HOW TO OPEN IT

  Windows:  unzip the folder (right-click the zip > Extract All),
            then double-click PyBrowser.bat

  Mac:      unzip the folder, then double-click PyBrowser.command


THE FIRST TIME

  It needs Python 3.10 or newer (64-bit) from
  https://www.python.org/downloads/ and an internet connection.
  It sets up the browser engine in a private folder: about 250 MB to
  download (550 MB on disk), so the first run can take a few minutes.
  After that it opens straight away.


IF YOUR COMPUTER WARNS YOU

  Windows and macOS both warn about files that came from the internet.
  Windows: choose "Run".
  Mac: if it is blocked, open System Settings > Privacy & Security,
  click "Open Anyway", then double-click the file again.


KEYS  (use Cmd instead of Ctrl on a Mac)

  Ctrl+T   new tab            Ctrl+W   close tab
  Ctrl+L   address bar        Ctrl+F   find in page
  Ctrl +/-/0   zoom           F5       reload
  Alt+Left / Alt+Right   back / forward
  F11      full screen
  Esc      leave full screen (in a game, the first Esc lets go of the mouse)


IF SOMETHING GOES WRONG

  Errors are written to error.log in the PyBrowser folder inside
  %APPDATA% (Windows) or ~/Library/Application Support (Mac).


TO REMOVE IT

  Delete this folder, plus the PyBrowser folders in %LOCALAPPDATA% and
  %APPDATA% (Windows) or in ~/Library/Application Support (Mac).
