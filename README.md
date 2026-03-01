# Audiobook Converter

A lightweight macOS application built with Python that merges multiple MP3 or M4B audio files into a single M4B audiobook file. It features metadata extraction (Title and Author) and allows you to attach a custom cover image.

## System Prerequisites

Before working with this project, ensure you have the required system dependencies installed via Homebrew.

1. **Homebrew**: The macOS package manager.
   ```bash
   /bin/bash -c "$(curl -fsSL [https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh](https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh))"
   ```
2. **FFmpeg**: The core audio processing tool.
   ```bash
   brew install ffmpeg
   ```
3. **Python 3.12 & Tkinter**: Ensure you have Python 3.12 and the Tkinter GUI library properly linked on macOS.
   ```bash
   brew install python@3.12 python-tk@3.12
   ```
4. **Poetry**: The dependency manager used for this project.
   ```bash
   brew install poetry
   ```

## Development Setup

This project uses Poetry to manage dependencies and virtual environments.

1. Clone or download this repository.
2. Navigate to the project folder in your Terminal.
3. Tell Poetry to use the specific Python 3.12 binary from Homebrew:
   ```bash
   poetry env use $(brew --prefix python@3.12)/bin/python3.12
   ```
4. Install all required packages (`mutagen`, `pyinstaller`):
   ```bash
   poetry install
   ```
5. Run the app directly from source to test it:
   ```bash
   poetry run python audiobook_converter.py
   ```

## How to Build the Mac App (.app)

To package the Python script into a standalone macOS application with a custom icon:

1. Ensure you have an icon file named `icon.icns` in the project root folder.
2. Run the PyInstaller build command through Poetry:
   ```bash
   poetry run pyinstaller --windowed --onefile --noconfirm --name "Audiobook Converter" --icon=icon.icns audiobook_converter.py
   ```
3. Once complete, you will find `Audiobook Converter.app` inside the newly created `dist` folder.

## Installation & Usage

1. Drag and drop the `Audiobook Converter.app` from the `dist` folder into your Mac's **Applications** folder.
2. Double-click the app to open it. 
3. Click "Select Folder" or "Select Files", fill in the metadata, choose an optional cover image, and click "Merge into Audiobook"!

### Troubleshooting: App won't open?
If macOS silently blocks the app from opening (due to Gatekeeper restrictions on unsigned developer apps), open your Terminal and run this command:
```bash
xattr -cr "/Applications/Audiobook Converter.app"
```