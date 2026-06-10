# 💻 System Requirements

## Raptor FWMS v2.2.0

---

## 📊 Minimum Requirements

| Component | Requirement |
|-----------|-------------|
| **Operating System** | Windows 10 (64-bit) Build 19041+ |
| **Processor** | 1 GHz dual-core processor |
| **RAM** | 512 MB available |
| **Storage** | 50 MB free disk space |
| **Display** | 1024x768 resolution |
| **Permissions** | Administrator access (for full functionality) |
| **Internet** | Not required (offline operation) |

## 🚀 Recommended Requirements

| Component | Requirement |
|-----------|-------------|
| **Operating System** | Windows 10 22H2 (64-bit) or Windows 11 23H2 |
| **Processor** | 2 GHz quad-core processor or better |
| **RAM** | 2 GB available |
| **Storage** | 100 MB free disk space (SSD recommended) |
| **Display** | 1920x1080 resolution |
| **Permissions** | Administrator access |
| **Internet** | Not required |

---

## 🖥️ Supported Operating Systems

### Fully Supported ✅

| OS Version | Edition | Architecture | Status |
|------------|---------|--------------|--------|
| Windows 11 24H2 | All Editions | x64 | ✅ Full Support |
| Windows 11 23H2 | All Editions | x64 | ✅ Full Support |
| Windows 11 22H2 | All Editions | x64 | ✅ Full Support |
| Windows 10 22H2 | All Editions | x64 | ✅ Full Support |
| Windows 10 21H2 | All Editions | x64 | ✅ Full Support |

### Limited Support ⚠️

| OS Version | Notes |
|------------|-------|
| Windows 10 1809-20H2 | May work but not actively tested |
| Windows Server 2019/2022 | Works but not optimized for server use |
| Windows 10 32-bit | Not recommended (untested) |

### Not Supported ❌

| OS Version | Reason |
|------------|--------|
| Windows 7/8/8.1 | End of life, netsh commands differ |
| Windows XP/Vista | Not compatible |
| macOS | Windows-only application (uses netsh) |
| Linux | Windows-only application (uses netsh) |

---

## 🐍 Python Requirements (Source Execution Only)

If running from source code:

| Component | Minimum | Recommended |
|-----------|---------|--------------|
| Python | 3.10 | 3.12 |
| pip | 21.0+ | Latest |
| Virtual Environment | Optional | Recommended |

### Required Python Packages
pystray==0.19.5
Pillow==10.2.0

text

### Optional Development Packages
pyinstaller==6.0+ # For building EXE
pytest==8.0+ # For running tests
black==24.0+ # For code formatting
flake8==7.0+ # For linting

text

---

## 💾 Storage Requirements

### Application Size

| Component | Size |
|-----------|------|
| Executable (EXE) | ~20-25 MB |
| Settings File | <1 KB |
| Log Files | Variable (typically <1 MB) |
| Total Installed | ~25 MB |

### Log File Growth

| Usage Pattern | Monthly Log Size |
|---------------|------------------|
| Light Use (few toggles/day) | ~100 KB |
| Moderate Use (10-20 toggles/day) | ~500 KB |
| Heavy Use (50+ toggles/day) | ~2 MB |

**Recommendation:** Clear logs periodically or disable logging if storage is limited.

---

## 🔒 Permission Requirements

### Required Permissions

| Permission | Purpose | Required |
|------------|---------|----------|
| Administrator | Firewall configuration | ⚠️ For full functionality |
| File System Read/Write | Settings and logs | ✅ Always |
| Registry Access | Startup configuration | Optional |
| System Tray Access | Minimize to tray | ✅ Always |

### Why Administrator Access?

Raptor FWMS requires administrator privileges to:
- Enable/disable Windows Firewall
- Modify firewall rules
- Access firewall status

**Without administrator access:**
- ✅ Application launches normally
- ✅ View-only mode available
- ✅ Settings can be changed
- ❌ Cannot enable/disable firewall
- ⚠️ Warning displayed

---

## 🔧 Hardware Compatibility

### Tested Hardware

| Hardware | Status |
|----------|--------|
| Intel Core i3/i5/i7/i9 (8th Gen+) | ✅ Tested |
| AMD Ryzen 3/5/7/9 (2000 Series+) | ✅ Tested |
| Intel Core 2 Duo | ✅ Tested (adequate) |
| AMD Athlon | ⚠️ Untested (should work) |
| ARM-based Windows | ❌ Not supported |
| Virtual Machines | ✅ Tested (VMware, Hyper-V, VirtualBox) |

### Display Support

| Resolution | UI Scaling | Status |
|------------|------------|--------|
| 3840x2160 (4K) | 150-200% | ✅ Tested |
| 2560x1440 (2K) | 125-150% | ✅ Tested |
| 1920x1080 (FHD) | 100-125% | ✅ Optimal |
| 1366x768 (HD) | 100% | ✅ Tested |
| 1024x768 | 100% | ⚠️ Minimum |

---

## 🌐 Network Requirements

### Internet Access
- **Not Required** for normal operation
- **Optional** for:
  - Downloading updates from GitHub
  - Accessing documentation online
  - Reporting issues

### Firewall Interaction
- Communicates with Windows Firewall API locally
- No outbound network connections
- No telemetry or data collection
- No automatic updates

---

## 📦 Installation Requirements

### Pre-built EXE
- No additional software required
- Just download and run

### From Source
- Python 3.10+
- pip package manager
- Git (for cloning)

### Building from Source
- PyInstaller 6.0+
- All runtime dependencies
- Administrator privileges for testing

---

## 🔄 Upgrade Requirements

### Version Compatibility

| Current Version | Upgrade Path | Data Preserved |
|-----------------|--------------|----------------|
| 2.1.x → 2.2.x | Direct upgrade | ✅ Settings and logs |
| 2.0.x → 2.2.x | Direct upgrade | ✅ Settings and logs |
| 1.x.x → 2.x.x | Clean install | ❌ Settings reset |

### Upgrade Steps
1. Backup `settings.json` (optional)
2. Download new version
3. Replace old executable
4. Launch new version
5. Settings auto-migrated

---

## ⚡ Performance Benchmarks

| Metric | Value |
|--------|-------|
| Application Startup Time | <1 second |
| Memory Usage (Idle) | ~30-40 MB |
| Memory Usage (Active) | ~40-50 MB |
| CPU Usage (Idle) | <0.1% |
| Status Check Interval | 3 seconds |
| Firewall Toggle Response | <2 seconds |

---

## 🛡️ Security Software Compatibility

| Software | Compatibility | Notes |
|----------|---------------|-------|
| Windows Defender | ✅ Full | No conflicts |
| Bitdefender | ✅ Full | May flag as "firewall tool" |
| Kaspersky | ✅ Full | Add to trusted apps |
| Norton | ✅ Full | Allow in firewall settings |
| McAfee | ✅ Full | May show warning |
| Malwarebytes | ✅ Full | No issues |
| ZoneAlarm | ⚠️ Limited | May conflict with Windows Firewall control |

---

## 📋 Pre-Installation Checklist

Before installing Raptor FWMS:

- [ ] Windows 10/11 64-bit
- [ ] Administrator account available
- [ ] 50 MB free disk space
- [ ] No conflicting firewall software
- [ ] Windows Firewall service running
- [ ] Antivirus configured to allow

---

## ❓ FAQ

**Q: Can I run this on Windows 7?**
A: No, Windows 7 is not supported. Use Windows 10 or 11.

**Q: Does it work on 32-bit Windows?**
A: It may work but is not tested or recommended.

**Q: Can I use it on a server?**
A: Yes, but it's optimized for desktop use.

**Q: Does it require internet?**
A: No, it works completely offline.

**Q: Will it conflict with my antivirus?**
A: Generally no, but some antivirus may flag it. Add to exceptions if needed.

---

## 📞 Support

If you encounter issues meeting these requirements:
- [Open an Issue](https://github.com/Raptor-1996/Raptor_FWMS/issues)
- [Email Support](mailto:Ebirom1996@gmail.com)
- [Discussions](https://github.com/Raptor-1996/Raptor_FWMS/discussions)

---

**Last Updated:** June 2026  
**Document Version:** 1.0