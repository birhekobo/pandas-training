# Contributing to Pandas Training Course

Thank you for your interest in contributing! We welcome contributions from everyone.

## Code of Conduct

Be respectful, inclusive, and professional. Harassment or discriminatory behavior will not be tolerated.

## How to Contribute

### Reporting Issues

- Use the issue templates
- Provide clear reproduction steps
- Include environment details (OS, Python version, package versions)

### Suggesting Enhancements

- Open a feature request issue
- Describe the enhancement and its benefits
- Provide examples if applicable

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Follow existing code style and structure
4. Write tests for new functionality
5. Update documentation as needed
6. Run tests before submitting
7. Submit a pull request with a clear description

## Development Setup

```bash
# Fork and clone
git clone https://github.com/yourusername/pandas-training.git
cd pandas-training

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install
```

## Coding Standards

- Follow PEP 8 style guide
- Use type hints for all function signatures
- Write docstrings for all functions and classes
- Keep functions focused and modular
- Include error handling
- Write tests for all new functionality

## Notebook Standards

- Include learning objectives at the top
- Use markdown cells for explanations
- Keep code cells focused and well-documented
- Include exercises and solutions
- Ensure notebooks run end-to-end

## Documentation Standards

- Use MyST Markdown for documentation
- Include code examples in documentation
- Keep language beginner-friendly
- Add notes, warnings, and tips where appropriate

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Test specific module
pytest tests/test_module01.py
```

## Git Workflow

1. Keep your fork synced with main
2. Use meaningful commit messages
3. Rebase before merging
4. Squash commits if needed

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
