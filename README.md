# Python uv Project Template

A modern Python project template using [uv](https://docs.astral.sh/uv/) - an extremely fast Python package and project manager.

## What is uv?

uv is a modern Python package and project manager designed to be a faster, simpler alternative to traditional tools like `pip` and `virtualenv`. It:

- **Automatically manages virtual environments** - no more manual `venv` creation
- **Resolves dependencies faster** - up to 10-100x faster than pip
- **Uses modern standards** - fully compliant with PEP 621 (pyproject.toml)
- **Simplifies workflows** - fewer commands to remember and execute

### Why use uv instead of pip/virtualenv?

| Traditional Workflow | uv Workflow |
|---------------------|-------------|
| `python -m venv .venv` | `uv sync` |
| `source .venv/bin/activate` | (automatic) |
| `pip install -r requirements.txt` | (handled by uv sync) |
| `python script.py` | `uv run python script.py` |

## Project Structure

```sh
project_name/
├── pyproject.toml            # Project configuration and dependencies
├── uv.lock                   # Exact dependency versions (like package-lock.json)
├── src/
│   └── project_name/
│       ├── __init__.py
│       ├── main.py           # Main entry point
│       └── moduleA/
│           ├── __init__.py
│           └── operations.py # Utility functions
└── .venv/                    # Virtual environment (auto-created by uv)
```

### Key Files Explained

- **`pyproject.toml`**: Central configuration file defining your project, dependencies, and scripts
- **`uv.lock`**: Lock file that pins exact dependency versions for reproducible builds
- **`src/project_name/`**: Source code directory following Python packaging standards
- **`.venv/`**: Virtual environment automatically created and managed by uv

## Quick Start Guide
### 1. Install uv

```bash
pip install uv
```

### 2. Set Up Your Project

```bash
# In your project root
# Create and activate the virtual environment, install dependencies
uv sync
```

**What `uv sync` does:**
- Creates a virtual environment (`.venv/`)
- Installs all dependencies from `pyproject.toml`
- Updates the `uv.lock` file with exact versions

## Running Your Project

### Method 1: Using `uv run`

```bash
# Run the main script
uv run src/project_name/main.py

# Run any Python module
uv run python -m project_name.main
```

**Why use `uv run`?**
- Automatically uses the project's virtual environment
- No need to manually activate/deactivate environments
- Works consistently across different operating systems

### Method 2: Using Script Shortcuts

The project defines convenient scripts in `pyproject.toml`:

```toml
[project.scripts]
main = "project_name.main:main"
moduleA = "project_name.moduleA.operations:main"
```

Run them directly:

```bash
# Run the main script
uv run main

# Run the moduleA script
uv run moduleA
```

### Method 3: Direct Python Execution

```bash
# Option 1: Run as a module
python -m project_name.main

# Option 2: Run the Python file directly
python src/project_name/main.py
```

**Note:** For direct execution, make sure you've activated the virtual environment first:

```bash
# macOS and Linux
source .venv/bin/activate

# Windows (Command Prompt)
.venv\Scripts\activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

## Managing Dependencies

uv makes dependency management simple and intuitive.

### Adding New Dependencies

```bash
# Add a single package
uv add requests

# Add development dependencies
uv add --dev pytest

# Add multiple packages at once
uv add requests pytest black
```

**What happens when you add a package:**
- Updates `pyproject.toml` with the new dependency
- Updates `uv.lock` with the exact version
- Installs the package in the virtual environment

### Removing Dependencies

```bash
# Remove a package
uv remove requests

# Remove development dependencies
uv remove --dev pytest
```

### Updating Dependencies

```bash
# Update all dependencies to latest compatible versions
uv sync --upgrade

# Update a specific package
uv add --upgrade requests

# Update only dev dependencies
uv sync --upgrade --dev
```

### Checking Installed Packages

```bash
# List all installed packages
uv pip list

# Show dependency tree
uv pip tree

# Check for outdated packages
uv pip list --outdated
```

## Development Workflow

### Virtual Environment Management

uv handles virtual environments automatically, but you can still manage them manually if needed:

```bash
# Create a new virtual environment
uv venv

# Use a specific Python version
uv venv --python 3.11

# Remove the virtual environment
uv venv --delete
```

### Best Practices

1. **Always use `uv sync` after cloning** - ensures all dependencies are installed
2. **Commit `uv.lock` to version control** - ensures reproducible builds
3. **Use `uv add` and `uv remove`** - don't edit `pyproject.toml` manually
4. **Run commands with `uv run`** - avoids environment activation issues
5. **Regularly update dependencies** - `uv sync --upgrade` to get security updates

## Troubleshooting

### Common Issues and Solutions

#### 1. Dependency conflicts

**Problem:** Packages have conflicting dependencies

**Solution:**
```bash
# Update lock file with latest compatible versions
uv sync --upgrade

# Check dependency tree
uv pip tree

# If conflicts persist, try updating specific packages
uv add --upgrade package-name
```

#### 2. Python version compatibility

**Problem:** Project requires a different Python version

**Solution:**
```bash
# Check requires-python version in pyproject.toml
# Use a specific Python version for the virtual environment
uv venv --python 3.11
uv sync
```

### Getting Help

If you encounter issues:

1. **Check uv documentation:** https://docs.astral.sh/uv/
2. **Run with verbose output:** `uv --verbose sync`
3. **Check for known issues:** https://github.com/astral-sh/uv/issues

## Advanced Usage

### Working with Multiple Python Versions

```bash
# Run commands with different Python versions
uv run --python 3.11 python --version
```

### Creating Standalone Executables

```bash
# Package your application
uv build

# Create a standalone executable
uv run python -m PyInstaller --onefile src/project_name/main.py
```
