# 🤝 Contributing to Raptor FWMS

First off, thank you for considering contributing to Raptor FWMS! 🎉

This document provides guidelines and instructions for contributing to this project.

## 📖 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Documentation](#documentation)
- [Community](#community)

## Code of Conduct

### Our Pledge

In the interest of fostering an open and welcoming environment, we pledge to make participation in our project a harassment-free experience for everyone.

### Our Standards

✅ **Encouraged Behavior:**
- Being respectful and inclusive
- Accepting constructive criticism
- Focusing on what's best for the community
- Showing empathy towards others

❌ **Unacceptable Behavior:**
- Harassment, trolling, or insulting comments
- Publishing others' private information
- Sexual content or unwelcome advances
- Other unprofessional conduct

## How Can I Contribute?

### 🐛 Bug Reports

Before submitting a bug report:
1. Check [existing issues](https://github.com/Raptor-1996/Raptor_FWMS/issues)
2. Update to the latest version
3. Gather relevant information

**Bug Report Template:**
```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g., Windows 10 22H2]
- Version: [e.g., 2.2.0]
- Python Version: [if running from source]

**Additional context**
Any other relevant information.
```
✨ Feature Requests
Feature Request Template:

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
What you want to happen.

**Describe alternatives you've considered**
Alternative solutions or features.
```

**Additional context**
Any other relevant information.
💻 Code Contributions
Areas where help is especially welcome:

🎨 UI/UX improvements

🌐 New language translations

🔧 Performance optimization

📝 Documentation improvements

🧪 Test coverage

🐛 Bug fixes

Development Setup
Prerequisites
bash
# Required software
- Python 3.10 or higher
- Git
- Windows OS (for testing)

# Clone repository
```
git clone https://github.com/Raptor-1996/Raptor_FWMS.git
cd Raptor_FWMS
```

# Create virtual environment
```
python -m venv venv
venv\Scripts\activate  # On Windows
```

# Install dependencies
```
pip install -r requirements.txt
```

# Install development dependencies
```
pip install pyinstaller pytest black flake8
```

# Project Structure
text
Raptor_FWMS/
├── main.py              # Main application
├── requirements.txt     # Dependencies
├── resources/           # Icons and assets
├── logs/               # Application logs
├── tests/              # Test files
└── docs/               # Documentation

#Pull Request Process
1. Before You Start
🔍 Search existing PRs and issues

💬 Discuss major changes in an issue first

🌿 Create a feature branch from main

2. Branch Naming
text
feature/description    # New features
bugfix/description     # Bug fixes
docs/description      # Documentation
i18n/language         # Translations
refactor/description  # Code refactoring
3. Commit Messages
Follow Conventional Commits:

text
feat: Add dark mode toggle
fix: Resolve tray icon memory leak
docs: Update installation guide
i18n: Add German translation
refactor: Optimize status check loop
4. Code Review Checklist
Code follows PEP 8 style guide

Comments are clear and helpful

No commented-out code

Variables and functions are well-named

Error handling implemented

Threading properly managed

UI elements follow existing patterns

5. Submitting PR
Update your branch with latest main

Run tests if available

Fill out the PR template

Request review from maintainers

Address review feedback

Coding Standards
Python Style Guide
python
# ✅ Good
def enable_firewall(self):
    """Enable Windows Firewall."""
    if not Firewall.is_admin():
        self.show_admin_warning()
        return
    
    success = Firewall.set_state(True)
    if success:
        self.add_log("✅ Firewall enabled")

# ❌ Bad
def enable_fw(self):
    if !Firewall.is_admin(): self.show_admin_warning(); return
    if Firewall.set_state(True): self.add_log("✅ Firewall enabled")
Naming Conventions
Classes: PascalCase (e.g., FirewallManager)

Functions/Methods: snake_case (e.g., get_status())

Variables: snake_case (e.g., current_status)

Constants: UPPER_CASE (e.g., APP_NAME)

Private members: _leading_underscore (e.g., _internal_method())

UI Guidelines
Use existing color schemes (dark: #1E1E1E/#FF8C00, light: #F0F0F0/#333333)

Maintain consistent padding (15px) and spacing

Follow existing button styles

Use Segoe UI font family

Add tooltips for complex features

Testing Guidelines
Manual Testing Checklist
Application launches without errors

Firewall enable/disable works

Status updates correctly

Language toggle works

Theme toggle works

System tray functions properly

Settings persist after restart

Admin warning shows when needed

Logs write correctly

UI renders correctly at different sizes

Test Scenarios
text
1. Fresh install test
2. Settings persistence test
3. Admin/non-admin test
4. Theme switching test
5. Language switching test
6. System tray functionality test
7. Resource cleanup test
8. Concurrent operation test
Documentation
Code Documentation
Use docstrings for all classes and methods

Explain complex logic with comments

Keep documentation up-to-date with code changes

Docstring Template
python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of function.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    
    Raises:
        ExceptionType: When and why
    
    Example:
        >>> function_name("test", 42)
        True
    """
Community
🌟 Recognition
All contributors will be recognized in:

GitHub Contributors list

Release notes

Project README

📞 Communication Channels
Issues: Bug reports and feature requests

Discussions: General Q&A and ideas

Email: Ebirom1996@gmail.com

🏆 Contribution Levels
Level	Requirements
🥉 Contributor	1+ merged PR
🥈 Regular Contributor	5+ merged PRs
🥇 Core Contributor	10+ merged PRs, active reviewer
👑 Maintainer	Invited by project owner
📋 Pull Request Template
markdown
## Description
[Describe your changes]

## Type of Change
- [ ] 🐛 Bug fix
- [ ] ✨ New feature
- [ ] 📝 Documentation
- [ ] 🌐 Translation
- [ ] ♻️ Refactoring
- [ ] 🎨 UI/UX

## Testing
- [ ] Manual testing completed
- [ ] No regressions observed

## Screenshots
[If applicable]

## Checklist
- [ ] Code follows style guide
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] No breaking changes

## Related Issues
Closes #[issue_number]
