# 🔒 Security Policy

## Supported Versions

| Version | Supported          | Notes                                    |
|---------|--------------------|------------------------------------------|
| 2.2.x   | ✅ Active Support  | Latest stable release                    |
| 2.1.x   | ⚠️ Security Fixes  | Critical security patches only           |
| 2.0.x   | ❌ End of Life      | No longer supported                      |
| 1.x.x   | ❌ End of Life      | No longer supported                      |

## Reporting a Vulnerability

### 🚨 Critical & High Severity Issues

If you discover a **critical** or **high-severity** security vulnerability:

1. **DO NOT** create a public GitHub Issue
2. **DO NOT** disclose the vulnerability publicly
3. **DO** email us immediately at: [Ebirom1996@gmail.com](mailto:Ebirom1996@gmail.com)
4. Include `[SECURITY]` in the email subject line
5. Provide detailed information about the vulnerability

### 📧 What to Include in Your Report
Subject: [SECURITY] Brief description of vulnerability

Body:

Description of the vulnerability

Steps to reproduce

Potential impact

Suggested fix (if any)

Your contact information

Any relevant screenshots or proof of concept

text

### ⏱️ Response Timeline

| Severity | Initial Response | Fix Timeline |
|----------|------------------|--------------|
| Critical | Within 24 hours   | 48-72 hours  |
| High     | Within 48 hours   | 1 week       |
| Medium   | Within 1 week     | 2-4 weeks    |
| Low      | Within 2 weeks    | Next release |

### 🏆 Responsible Disclosure

We follow responsible disclosure practices:

1. Acknowledge receipt of your report within 24-48 hours
2. Investigate and validate the issue
3. Develop and test a fix
4. Release a security patch
5. Public disclosure after patch is available (minimum 30 days after fix)
6. Credit the reporter (unless you wish to remain anonymous)

## Security Best Practices

### For Users

#### 🔐 Running the Application
- ✅ **Always run as Administrator** - Required for firewall management
- ✅ **Verify downloads** - Only download from official GitHub releases
- ✅ **Keep updated** - Always use the latest version
- ❌ **Don't modify** - Avoid modifying application files manually
- ❌ **Don't share logs** - Log files may contain system information

#### 🛡️ Firewall Safety
- ⚠️ Disabling firewall exposes your system to threats
- ⚠️ Only disable firewall temporarily for troubleshooting
- ⚠️ Ensure other security measures are active if firewall is disabled
- ⚠️ Monitor logs for unauthorized firewall changes

### For Developers

#### Code Security
- All firewall operations use Windows native `netsh` commands
- No external network connections made by the application
- Logs stored locally with no remote transmission
- Settings stored in local JSON with no cloud sync
- Admin privileges verified before sensitive operations

#### Dependency Management
- Regular dependency audits recommended
- Use `pip-audit` to check for known vulnerabilities
- Keep Python and pip updated
- Review third-party library changes before updating

## Security Features

### 🔒 Built-in Protections

1. **Admin Privilege Check**
   - Application detects if run without administrator rights
   - Warning displayed to user
   - Firewall operations blocked without admin access

2. **Local-Only Operation**
   - No telemetry or data collection
   - No network connections established
   - All data stored locally on user's machine

3. **Log Security**
   - Logs stored in application directory only
   - No automatic log upload or sharing
   - Users can disable logging entirely
   - Clear logs function available

4. **Settings Protection**
   - Settings stored in JSON format locally
   - No cloud synchronization
   - Manual backup recommended for settings

## Known Security Considerations

### ⚠️ Important Notes

1. **Administrator Access**
   - The application requires administrator privileges
   - This is necessary for Windows Firewall API access
   - No way to manage firewall without elevated permissions

2. **Firewall Commands**
   - Uses Windows built-in `netsh advfirewall` commands
   - Commands are standard Windows operations
   - No custom or third-party firewall rules added

3. **System Tray**
   - Minimizes to system tray for convenience
   - Can be exited completely from tray menu
   - No hidden processes after exit

## Vulnerability Disclosure Program

### 🎯 Scope

The following are in scope for vulnerability reporting:

- ✅ Application code (main.py and related files)
- ✅ Build scripts and configuration
- ✅ Dependencies (as used by the application)
- ✅ Installer and packaging

### ❌ Out of Scope

- Windows Firewall API (Microsoft's responsibility)
- Operating system vulnerabilities
- Issues caused by user misconfiguration
- Social engineering attacks
- Physical security issues
- Third-party websites or services

### 🏅 Hall of Fame

We maintain a Hall of Fame for security researchers who responsibly disclose vulnerabilities:

| Researcher | Vulnerability | Date | Severity |
|------------|---------------|------|----------|
| (Empty) | Be the first! | - | - |

## Security Updates

### 🔄 Update Process

1. Security patches are released as soon as possible
2. Critical fixes may be released outside regular release cycle
3. All users are encouraged to update immediately
4. Release notes will indicate security-related changes

### 📢 Notification Channels

- GitHub Releases: [Releases Page](https://github.com/Raptor-1996/Raptor_FWMS/releases)
- GitHub Security Advisories: [Security Tab](https://github.com/Raptor-1996/Raptor_FWMS/security)

## Compliance

### 📋 Standards

This project aims to comply with:

- OWASP Top 10 recommendations
- CWE Top 25 mitigation strategies
- Responsible disclosure best practices

### 🔍 Security Audits

| Date | Auditor | Scope | Findings | Status |
|------|---------|-------|----------|--------|
| 2026-Q2 | Internal Review | Full codebase | None critical | ✅ Passed |

---

## 📞 Contact

For security-related inquiries:
- **Email:** [Ebirom1996@gmail.com](mailto:Ebirom1996@gmail.com)
- **Subject:** Must include `[SECURITY]`
- **PGP Key:** Available upon request

---

**Last Updated:** June 2026  
**Version:** 1.0  
**Policy Owner:** Raptor1996