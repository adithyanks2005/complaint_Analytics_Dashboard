# Contributing to Complaint Analytics Dashboard

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## 🎯 Code of Conduct

- Be respectful and inclusive
- No harassment or discrimination
- Report issues privately to maintainers
- Focus on the problem, not the person

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- Git
- Virtual environment manager (venv)
- GitHub account

### Setup Development Environment

1. **Fork the repository**
   - Click "Fork" on the GitHub repository
   - Clone your fork locally

2. **Clone your fork**
```bash
git clone https://github.com/YOUR_USERNAME/Complaint_Analytics_Dashboard.git
cd Complaint_Analytics_Dashboard
```

3. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Install development dependencies**
```bash
pip install -r requirements.txt
pip install black isort flake8 pytest pytest-cov
```

5. **Create a feature branch**
```bash
git checkout -b feature/your-feature-name
git checkout -b fix/your-bug-fix
git checkout -b docs/your-documentation
```

## 📝 Development Workflow

### 1. Making Changes

- Keep commits atomic and meaningful
- Update tests alongside code changes
- Follow the existing code style
- Add docstrings to functions

### 2. Code Standards

**Follow PEP 8:**
```python
# Good
def calculate_metrics(dataframe: pd.DataFrame) -> dict:
    """Calculate dashboard metrics from complaint data."""
    total = len(dataframe)
    return {"total": total}

# Avoid
def calc(df):
    return len(df)
```

**Use type hints:**
```python
from typing import Dict, List, Optional

def process_complaints(
    complaints: List[Dict],
    status_filter: Optional[str] = None
) -> Dict:
    """Process and filter complaints."""
    pass
```

**Write docstrings:**
```python
def get_complaint(complaint_id: str) -> Optional[Dict]:
    """
    Retrieve complaint by ID.
    
    Args:
        complaint_id: The unique complaint identifier
        
    Returns:
        Dictionary with complaint details or None if not found
        
    Raises:
        ValueError: If complaint_id is empty
    """
    pass
```

### 3. Testing

**Write tests for new features:**
```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_analytics.py -v

# Run with coverage
pytest --cov=backend --cov=frontend tests/
```

**Test structure:**
```python
class TestMyFeature:
    """Tests for my feature."""
    
    def test_valid_case(self):
        """Test happy path."""
        result = my_function("valid_input")
        assert result == expected_value
    
    def test_edge_case(self):
        """Test edge case."""
        result = my_function("")
        assert result is None
```

### 4. Linting & Formatting

**Format code with Black:**
```bash
black backend/ frontend/
```

**Sort imports with isort:**
```bash
isort backend/ frontend/
```

**Check style with Flake8:**
```bash
flake8 backend/ frontend/
```

## 📤 Submitting Changes

### 1. Commit Message Format

```
[TYPE] Short description (50 chars max)

Detailed explanation of the change:
- What was changed
- Why it was changed
- How it works

Fixes #123  (if fixing an issue)
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style changes
- `refactor`: Code refactoring
- `perf`: Performance improvement
- `test`: Test additions/modifications
- `ci`: CI/CD changes

**Examples:**
```
feat: Add email validation to complaint form

- Implement is_valid_email() in utils.py
- Add email validation to complaint model
- Display validation error message in UI

Fixes #42
```

```
fix: Resolve pincode lookup edge case

The pincode lookup was failing for pincodes starting with 0.
Updated validation regex to handle leading zeros properly.
```

### 2. Push your branch
```bash
git push origin feature/your-feature-name
```

### 3. Create a Pull Request

- Go to GitHub and click "Compare & pull request"
- Provide a clear PR title and description
- Link related issues using `Fixes #123` or `Closes #456`
- Ensure CI/CD checks pass
- Request review from maintainers

## 🔄 Pull Request Guidelines

### PR Title
- Use clear, descriptive title
- Follow format: `[TYPE] Description`
- Examples:
  - `[feat] Add complaint export to CSV`
  - `[fix] Fix date range filter bug`
  - `[docs] Update API documentation`

### PR Description
```markdown
## Description
Brief description of the changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Breaking change

## Changes
- List of specific changes made
- File names modified
- New files added

## Testing
- How to test these changes
- Any test cases added
- Steps to reproduce (if fixing a bug)

## Screenshots/Videos
(If applicable, add UI changes)

## Checklist
- [ ] Code follows style guidelines
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests passing locally
- [ ] No new warnings/errors

## Related Issues
Fixes #123, Closes #456
```

## 🐛 Reporting Issues

### Bug Report Template
```markdown
## Description
Clear description of the bug.

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Screenshots/Logs
Attach relevant logs or screenshots

## Environment
- OS: (Windows/Linux/macOS)
- Python: 3.9/3.10/3.11
- Browser: (if relevant)

## Additional Context
Any other relevant information
```

### Feature Request Template
```markdown
## Summary
Brief description of the feature

## Problem Statement
What problem does this solve?

## Proposed Solution
How should this feature work?

## Alternatives Considered
Other possible solutions

## Example Usage
How users would interact with this
```

## 📚 Documentation

### Update Documentation for:
- New features
- API changes
- Configuration options
- Breaking changes

### Documentation Standards
- Use clear, simple language
- Provide examples
- Include relevant links
- Update README.md if needed
- Add docstrings to all functions

## 🚨 Release Process

### Version Numbers
Follow Semantic Versioning: `MAJOR.MINOR.PATCH`
- MAJOR: Breaking changes
- MINOR: New features (backward compatible)
- PATCH: Bug fixes

### Release Steps
1. Update version in code
2. Update CHANGELOG.md
3. Create git tag
4. Push to GitHub
5. Create GitHub Release
6. Deploy to production

## ❓ Questions & Support

- **Documentation**: Check [README.md](README.md)
- **Issues**: Search [GitHub Issues](https://github.com/adithyanks2005/Complaint_Analytics_Dashboard/issues)
- **Discussions**: [GitHub Discussions](https://github.com/adithyanks2005/Complaint_Analytics_Dashboard/discussions)
- **Email**: support@dashboard.local

## 📖 Additional Resources

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Flow Guide](https://guides.github.com/introduction/flow/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Type Hints Guide](https://docs.python.org/3/library/typing.html)

---

Thank you for contributing! 🎉

## 🚀 Running the app
   ```bash
   streamlit run frontend/streamlit_app.py
   ```

## 🧪 Testing
- Run the test suite:
  ```bash
  pytest tests -q
  ```
- New tests should be placed under the `tests/` directory and follow the `test_*.py` naming convention.

## 🛠️ Code Style
- **Formatting**: The project uses `flake8` with the configuration in `setup.cfg`. Run:
  ```bash
  flake8 backend/ --max-line-length=120
  ```
- **Pre‑commit**: We recommend installing pre‑commit hooks:
  ```bash
  pip install pre-commit
  pre-commit install
  ```

## 📦 Docker
- Build the image locally:
  ```bash
  docker build -t complaint-dashboard .
  ```
- Run the container:
  ```bash
  docker run -d -p 8501:8501 complaint-dashboard
  ```

## 📚 Documentation
- Keep the `README.md` up‑to‑date with any new features.
- Add changelog entries under a `CHANGELOG.md` file for major releases.

## 🐞 Reporting Issues
- Open an issue with a clear description, steps to reproduce, and expected vs. actual behavior.
- Include screenshots or logs when helpful.

## 🎉 Pull Requests
- Ensure all checks (lint, tests, Docker build) pass.
- Provide a concise PR title and description.
- Reference related issues (e.g., `Closes #12`).

Happy coding! 🚀
