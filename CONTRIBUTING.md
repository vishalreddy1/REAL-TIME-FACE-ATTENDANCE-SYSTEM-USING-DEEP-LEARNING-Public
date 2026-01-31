# Contributing to Face Attendance System

First off, thank you for considering contributing to Face Attendance System! It's people like you that make this project better for everyone.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How Can I Contribute?](#how-can-i-contribute)
3. [Development Setup](#development-setup)
4. [Coding Standards](#coding-standards)
5. [Commit Guidelines](#commit-guidelines)
6. [Pull Request Process](#pull-request-process)
7. [Reporting Bugs](#reporting-bugs)
8. [Suggesting Enhancements](#suggesting-enhancements)

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to [your.email@example.com].

### Our Standards

- Be respectful and inclusive
- Welcome newcomers and beginners
- Accept constructive criticism gracefully
- Focus on what is best for the community
- Show empathy towards other community members

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

**Bug Report Template:**
```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
 - OS: [e.g., Windows 10, Ubuntu 20.04]
 - Python version: [e.g., 3.8.5]
 - OpenCV version: [e.g., 4.8.1]

**Additional context**
Any other relevant information.
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title** and description
- **Use case**: Why would this enhancement be useful?
- **Possible implementation**: If you have ideas on how to implement it
- **Alternatives**: What alternatives have you considered?

### Your First Code Contribution

Unsure where to begin? Look for issues labeled:
- `good first issue` - Simple issues for beginners
- `help wanted` - Issues that need assistance

## Development Setup

1. **Fork the repository**
   ```bash
   # Click the 'Fork' button on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/face-attendance-system.git
   cd face-attendance-system
   ```

3. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/ORIGINAL_OWNER/face-attendance-system.git
   ```

4. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # If available
   ```

6. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

- **Line length**: Maximum 100 characters
- **Indentation**: 4 spaces (no tabs)
- **Imports**: Group in order - standard library, third-party, local
- **Docstrings**: Use Google style docstrings

### Example Code Style

```python
"""
Module description goes here.
"""

import os
import sys

import cv2
import numpy as np

from utils.face_detector import FaceDetector


class ExampleClass:
    """
    Brief description of the class.
    
    Attributes:
        attribute_name (type): Description of attribute.
    """
    
    def __init__(self, param1, param2):
        """
        Initialize ExampleClass.
        
        Args:
            param1 (str): Description of param1.
            param2 (int): Description of param2.
        """
        self.param1 = param1
        self.param2 = param2
    
    def method_name(self, arg1, arg2):
        """
        Brief description of method.
        
        Args:
            arg1 (type): Description of arg1.
            arg2 (type): Description of arg2.
            
        Returns:
            type: Description of return value.
            
        Raises:
            ValueError: When invalid input is provided.
        """
        if not arg1:
            raise ValueError("arg1 cannot be empty")
        
        # Implementation
        result = self._private_method(arg1, arg2)
        return result
    
    def _private_method(self, arg1, arg2):
        """Private methods start with underscore."""
        return arg1 + arg2
```

### Code Quality Tools

We recommend using these tools:

```bash
# Install tools
pip install pylint black isort mypy

# Format code
black your_file.py

# Sort imports
isort your_file.py

# Lint code
pylint your_file.py

# Type checking
mypy your_file.py
```

### Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for >80% code coverage

```bash
# Run tests
python -m pytest tests/

# Run with coverage
python -m pytest --cov=utils tests/
```

## Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(recognition): add support for multiple face recognition

Implemented simultaneous recognition of multiple faces in a single frame.
Addresses issue #42.

fix(camera): resolve camera initialization error on Windows

Fixed issue where camera would fail to initialize on Windows 10 due to
incorrect device index handling.

Closes #38

docs(readme): update installation instructions

Added detailed steps for macOS installation and troubleshooting section.
```

### Commit Best Practices

1. **Atomic commits**: Each commit should represent a single logical change
2. **Clear messages**: Write descriptive commit messages
3. **Test before commit**: Ensure code works and tests pass
4. **Small commits**: Break large changes into smaller commits

## Pull Request Process

1. **Update documentation**
   - Update README.md if needed
   - Add docstrings to new functions/classes
   - Update CHANGELOG.md

2. **Test your changes**
   ```bash
   python test_system.py
   python -m pytest tests/
   ```

3. **Format and lint**
   ```bash
   black .
   isort .
   pylint utils/
   ```

4. **Create Pull Request**
   - Use a clear title and description
   - Reference related issues
   - Add screenshots for UI changes
   - List any breaking changes

5. **PR Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Breaking change
   - [ ] Documentation update
   
   ## How Has This Been Tested?
   Describe testing process
   
   ## Checklist
   - [ ] My code follows the style guidelines
   - [ ] I have commented my code
   - [ ] I have updated documentation
   - [ ] I have added tests
   - [ ] All tests pass locally
   - [ ] I have updated CHANGELOG.md
   
   ## Screenshots (if applicable)
   
   ## Related Issues
   Closes #(issue number)
   ```

6. **Code Review Process**
   - Be open to feedback
   - Respond to comments
   - Make requested changes
   - Push updates to your branch

7. **After Approval**
   - Squash commits if needed
   - Maintainer will merge PR

## Reporting Bugs

### Security Vulnerabilities

**DO NOT** create public issues for security vulnerabilities. Instead, email [security@example.com] with:
- Description of vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### Regular Bugs

Create an issue with the bug report template and include:
- Clear, descriptive title
- Detailed steps to reproduce
- Expected vs actual behavior
- System information
- Error messages/logs
- Screenshots if applicable

## Suggesting Enhancements

We welcome enhancement suggestions! Include:
- **Clear description**: What enhancement you'd like to see
- **Use case**: Why is this useful?
- **Implementation ideas**: How could it be implemented?
- **Alternatives**: What alternatives exist?

## Development Tips

### Project Structure Understanding

```
face-attendance-system/
├── main.py              # Entry point
├── utils/               # Core modules
│   ├── face_detector.py
│   ├── face_recognizer.py
│   └── database_manager.py
├── models/              # Trained models
├── database/            # Data storage
└── tests/               # Test files
```

### Adding New Features

1. **Plan**: Discuss in an issue first
2. **Design**: Think about architecture
3. **Implement**: Write clean, documented code
4. **Test**: Add comprehensive tests
5. **Document**: Update relevant docs

### Debugging Tips

```python
# Enable verbose logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Use debugger
import pdb; pdb.set_trace()

# Profile performance
import cProfile
cProfile.run('your_function()')
```

## Questions?

- Check existing issues and documentation
- Join our community chat (if available)
- Email: your.email@example.com

## Attribution

This Contributing Guide is adapted from open-source contributing guidelines and best practices.

---

Thank you for contributing to Face Attendance System! 🎉
