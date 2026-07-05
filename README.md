# Python Development Setup

This workspace is configured for basic Python development with VS Code.

## Getting Started

1. Install Python 3.11+ from https://www.python.org/downloads/.
2. Install the VS Code Python extension.
3. Open this folder in VS Code.

## Recommended setup

- Create a virtual environment:
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
- Install dependencies:
  ```powershell
  pip install -r requirements.txt
  ```

## Run the sample app

- Use the VS Code Run and Debug panel or press `F5`.
- Or run from the terminal:
  ```powershell
  python main.py
  ```

## Notes

- `main.py` is a simple sample script.
- `.vscode/launch.json` provides a debug configuration.
- `.vscode/tasks.json` includes a task to run the main script.
