# Splunk EventGen Installation Guide

## Prerequisites

- Python 3.7-3.11 (Python 3.12+ not yet supported)
- Poetry 1.0.5 or later
- Git

## Installation Methods

### Method 1: Poetry Installation (Recommended)

```bash
# Clone the repository
git clone https://github.com/splunk/eventgen.git
cd eventgen

# Install dependencies and package
poetry install

# Activate the virtual environment
poetry shell

# Verify installation
python -c "import splunk_eventgen; print('Installation successful!')"
```

### Method 2: Build and Install with pip

```bash
# Clone the repository
git clone https://github.com/splunk/eventgen.git
cd eventgen

# Build the package
poetry build

# Install the wheel file (recommended over tar.gz)
pip install dist/splunk_eventgen-*.whl

# Verify installation
splunk_eventgen --help
```

### Method 3: Direct pip Installation

```bash
# Install directly from GitHub
pip install git+https://github.com/splunk/eventgen.git
```

## Troubleshooting

### Python Version Issues
- Ensure you're using Python 3.7-3.11
- Use pyenv or virtualenv to manage Python versions

### Dependency Conflicts
- If you encounter urllib3/requests conflicts, try:
  ```bash
  pip install --upgrade pip setuptools wheel
  pip install urllib3==1.24.2
  pip install dist/splunk_eventgen-*.whl
  ```

### Build Issues
- If Poetry build fails, ensure you have the correct Python version
- Try: `poetry env use python3.7`

### Network Issues
- If downloads fail, try using a different network or mirror
- Consider using `--trusted-host` flags if behind corporate firewall

## Development Setup

```bash
# Install development dependencies
poetry install --with dev

# Run tests
poetry run pytest

# Format code
poetry run black .
poetry run isort .
```

## Docker Installation

```bash
# Build the Docker image
docker build -f dockerfiles/Dockerfile . -t eventgen

# Run EventGen in Docker
docker run -it eventgen
``` 