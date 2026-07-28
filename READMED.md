# Python Developer Interview Test Project

## Overview

This repository contains a Python test project created for a developer interview. It is designed to showcase core Python skills such as clean code, testability, package management, and project structure.

## Objective

The goal of this project is to demonstrate the ability to:

- Understand and solve a technical problem using Python
- Organize code into a maintainable structure
- Use virtual environments and dependency management
- Write and run automated tests
- Document project setup and usage clearly

## Technologies

- Python 3
- Virtual environment (`venv`)
- Standard Python tooling and modules
- Optionally: `pytest` or built-in `unittest` for testing

## Project Structure

- `README.md` — project presentation and instructions
- `.gitignore` — files and directories to ignore in Git
- `venv/` — local virtual environment
- `src/` or `app/` — expected location for Python source code (if added)
- `tests/` — expected location for unit tests (if added)

## Setup

1. Create and activate a Python virtual environment:

   ```bash
   python -m venv venv
   source venv/Scripts/activate   # Windows
   source venv/bin/activate       # macOS / Linux
   ```

2. Install dependencies if a `requirements.txt` file exists:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the main Python module or script that implements the test requirements. For example:

```bash
python main.py
```

Adjust the command based on the actual entry point of the project.

## Testing

Use a test framework such as `pytest` or `unittest` to execute the project tests:

```bash
pytest
```

Or, if using built-in testing:

```bash
python -m unittest discover
```

## Notes

This repository is prepared for a developer interview and may be extended with additional code, tests, and documentation based on the test instructions.

If you need, I can also add a detailed project description based on the actual Python task or implement a sample solution structure.

## Contact

- By Nsengimana Francois
- LinkedIn: https://www.linkedin.com/in/your-profile
