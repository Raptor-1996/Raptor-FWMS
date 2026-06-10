# 🦅 Raptor FWMS - Firewall Management System

<div align="center">

![Raptor FWMS](https://img.shields.io/badge/Version-2.2.0-orange?style=for-the-badge&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-lightgrey?style=for-the-badge&logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-Apache%202.0-green?style=for-the-badge&logo=apache&logoColor=white)

**A powerful, lightweight, and modern Windows Firewall management tool with a sleek dark UI and system tray integration.**

[Features](#-features) • [Installation](#-installation) • [Screenshots](#-screenshots) • [Documentation](#-documentation) • [Contributing](#-contributing) • [License](#-license)

</div>

---

## 📖 About

**Raptor FWMS (Firewall Management System)** is a professional-grade Windows Firewall management application designed for users who want quick and easy control over their system's firewall. Built with Python and Tkinter, it provides a modern, responsive interface with both English and Persian language support.

The application runs silently in the system tray, allowing you to monitor and control your firewall without interrupting your workflow.

### Developer
- **Name:** Raptor1996
- **GitHub:** [github.com/Raptor-1996](https://github.com/Raptor-1996)
- **Email:** [Ebirom1996@gmail.com](mailto:Ebirom1996@gmail.com)
- **Year:** 2026

---

## ✨ Features

### Core Features
- 🔥 **One-Click Firewall Control** - Enable or disable Windows Firewall instantly
- 🎨 **Dark & Light Themes** - Beautiful dark theme (black & orange) + clean light theme
- 🌐 **Multi-Language Support** - English and Persian (Farsi) with instant switching
- 📋 **Comprehensive Logging** - All activities logged with timestamps
- 🔔 **System Tray Integration** - Minimize to tray, control firewall from context menu
- 🚀 **Startup with Windows** - Option to launch automatically with Windows
- 📊 **Real-Time Status** - Live firewall status indicator with auto-refresh

### UI/UX Features
- 🖥️ **Task Manager Integration** - Firewall status visible in window title
- 💾 **Persistent Settings** - All preferences saved automatically
- 🎯 **Intuitive Toggle Buttons** - Quick settings without opening new windows
- ⚡ **Responsive Design** - Smooth animations and instant feedback
- 🛡️ **Admin Privilege Detection** - Automatic warning when not running as administrator

### Technical Features
- 🔒 **Thread-Safe Operations** - Non-blocking UI during firewall operations
- 📝 **File-Based Logging** - Logs stored in organized directory structure
- 🔄 **Auto-Refresh** - Status updates every 3 seconds
- 💼 **Portable Build** - Single EXE file distribution

---

## 📸 Screenshots

<div align="center">

### Dark Theme
┌─────────────────────────────────────────┐
│ Raptor - Firewall Management │
│ System v2.2.0 │
│ │
│ ┌───────────────────────────────────┐ │
│ │ Firewall Status │ │
│ │ 🟢 ON │ │
│ │ │ │
│ │ [🟢 Enable] [🔴 Disable] │ │
│ └───────────────────────────────────┘ │
│ │
│ ┌───────────────────────────────────┐ │
│ │ 📋 Logs │ ℹ️ About │ │
│ │───────────────────────────────────│ │
│ │ [10:30:15] 🚀 Application Started │ │
│ │ [10:30:20] ✅ Firewall: ON │ │
│ └───────────────────────────────────┘ │
│ │
│ [🔄 Refresh] [🗑️ Clear] │
│ [🌐 EN/FA] [🌙 Dark] [📝 Log] │
│ [🚀 Startup] [💾 Save] │
└─────────────────────────────────────────┘

text

</div>

---

## 🚀 Installation

### Method 1: Download Pre-built EXE (Recommended)
1. Go to [Releases](https://github.com/Raptor-1996/Raptor_FWMS/releases)
2. Download `Raptor_FWMS.exe`
3. **Right-click** → **Run as Administrator**
4. Done! No installation required.

### Method 2: Run from Source
```bash
# Clone the repository
git clone https://github.com/Raptor-1996/Raptor_FWMS.git
cd Raptor_FWMS
```

# Install dependencies
```
pip install -r requirements.txt
```
# Run the application
```
python main.py
```

### Method 3: Build from Source

# Install build tools
```
pip install pyinstaller pystray Pillow
```

# Build executable
```
pyinstaller --onefile --windowed --name="Raptor_FWMS" --icon="resources/icon.ico" --uac-admin main.py
```

# Find the EXE in: dist/Raptor_FWMS.exe
📋 Requirements
See SYSTEM_REQUIREMENTS.md for detailed requirements.

Minimum Requirements
**OS:** Windows 10 (64-bit) or Windows 11
**RAM:** 512 MB
**Storage:** 50 MB free space
**Python:** 3.10+ (for source execution only)

🔧 Usage
Basic Usage
###Launch the application (as Administrator for full functionality)

###View Status - Current firewall state displayed prominently

###Enable/Disable - Click the buttons to toggle firewall

###System Tray - Right-click the tray icon for quick actions

#Keyboard Shortcuts
## Action Shortcut
Show/Hide Window>Double-click tray icon
Exit Application>Right-click tray → Exit

##Tray Menu Options
View Firewall Status - Current state displayed
Enable/Disable Firewall - Quick toggle
Show/Hide Window - Window visibility
Exit - Close application

# 🎨 Customization
##Language
Click 🌐 EN/FA button to switch between English and Persian.

##Theme
Click 🌙 Dark / ☀️ Light button to toggle between themes.

##Logging
Toggle 📝 Log ✅/❌ to enable/disable activity logging.

##Startup
Toggle 🚀 Startup ✅/❌ to run with Windows.

##Save Settings
Click 💾 Save to persist your preferences.

#📁 Project Structure
text
Raptor_FWMS/
├── main.py                  # Main application file
├── requirements.txt         # Python dependencies
├── settings.json            # User settings (auto-generated)
├── resources/
│   └── icon.ico             # Application icon
├── logs/
│   └── fwms_logs.txt        # Activity logs
├── README.md                # This file
├── LICENSE                  # Apache 2.0 License
├── CONTRIBUTING.md          # Contribution guidelines
├── SECURITY.md              # Security policy
└── SYSTEM_REQUIREMENTS.md   # System requirements

#🤝 Contributing
We welcome contributions! Please see CONTRIBUTING.md for detailed guidelines.

##Quick Start for Contributors
Fork the repository

Create a feature branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add some AmazingFeature')

Push to the branch (git push origin feature/AmazingFeature)

Open a Pull Request

##🔒 Security
For security concerns, please review our SECURITY.md policy.

Important Security Notes:

Always run as Administrator for full functionality

Application requires Windows Firewall API access

No data is transmitted externally

Logs are stored locally only

##📄 License
This project is licensed under the Apache License 2.0 - see the LICENSE file for details.

text
Copyright 2026 Raptor1996

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.

#🏆 Acknowledgments
Python Community - For amazing libraries

Tkinter - GUI framework

pystray - System tray functionality

Pillow - Image processing

#📞 Contact & Support
<div align="center">
Channel	Link
GitHub	github.com/Raptor-1996
Email	Ebirom1996@gmail.com
Issues	Report Bug
Discussions	Q&A
</div>

#⭐ Star History
If you find this project useful, please consider giving it a star! ⭐

<div align="center">
Made with ❤️ by Raptor1996

© 2026 Raptor FWMS. All rights reserved.

</div> ```