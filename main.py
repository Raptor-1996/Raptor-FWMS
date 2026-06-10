import sys
import os
import json
import subprocess
import datetime
import ctypes
import threading
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import pystray
from PIL import Image, ImageDraw

# ========== CONFIGURATION ==========
APP_NAME = "Raptor FWMS"
APP_FULL_NAME = "Raptor - Firewall Management System"
DEVELOPER = "Raptor1996"
GITHUB = "https://github.com/Raptor-1996"
EMAIL = "Ebirom1996@gmail.com"
YEAR = "2026"
VERSION = "2.2.0"


# ========== HELPER FUNCTIONS ==========
def get_base_path():
    if getattr(sys, 'frozen', False):
        return Path(sys._MEIPASS)
    else:
        return Path(__file__).parent


def get_writable_path(relative_path):
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).parent / relative_path
    else:
        return Path(__file__).parent / relative_path


# ========== PATHS ==========
BASE_DIR = get_base_path()
WRITABLE_DIR = get_writable_path("")
RESOURCES_DIR = BASE_DIR / "resources"
LOGS_DIR = WRITABLE_DIR / "logs"
SETTINGS_FILE = WRITABLE_DIR / "settings.json"
ICON_PATH = RESOURCES_DIR / "icon.ico"
LOGS_FILE = LOGS_DIR / "fwms_logs.txt"

LOGS_DIR.mkdir(parents=True, exist_ok=True)
RESOURCES_DIR.mkdir(parents=True, exist_ok=True)


class Logger:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def log(self, message, enabled=True):
        if not enabled:
            return
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        try:
            LOGS_DIR.mkdir(parents=True, exist_ok=True)
            with open(LOGS_FILE, "a", encoding="utf-8") as f:
                f.write(log_entry)
        except:
            pass


class Settings:
    DEFAULT = {
        "language": "english",
        "logging_enabled": True,
        "start_with_windows": False,
        "theme": "dark"
    }
    
    def __init__(self):
        self.data = self.load()
    
    def load(self):
        try:
            if SETTINGS_FILE.exists():
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    for key, value in self.DEFAULT.items():
                        if key not in loaded:
                            loaded[key] = value
                    return loaded
        except:
            pass
        self.save(self.DEFAULT.copy())
        return self.DEFAULT.copy()
    
    def save(self, data=None):
        if data:
            self.data = data
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=4, ensure_ascii=False)
        except:
            pass
    
    def get(self, key):
        return self.data.get(key, self.DEFAULT.get(key))
    
    def set(self, key, value):
        self.data[key] = value
        self.save()


class Lang:
    TEXTS = {
        "english": {
            "title": APP_FULL_NAME,
            "status": "Firewall Status",
            "on": "🟢 ON",
            "off": "🔴 OFF",
            "unknown": "⚠️ UNKNOWN",
            "turn_on": "Enable Firewall",
            "turn_off": "Disable Firewall",
            "logs": "Logs",
            "about": "About",
            "refresh": "Refresh Status",
            "clear": "Clear Logs",
            "exit": "Exit",
            "show": "Show Window",
            "hide": "Hide Window",
            "fw_status_tray": "Firewall: ",
            "admin_warn": "Run as Administrator to manage firewall!",
            "already_on": "Firewall is already enabled",
            "already_off": "Firewall is already disabled",
            "enabled": "Firewall enabled successfully",
            "disabled": "Firewall disabled successfully",
            "failed": "Operation failed!",
            "cleared": "Logs cleared",
            "confirm_exit": "Are you sure you want to exit?",
            "about_text": f"{APP_FULL_NAME}\nVersion {VERSION}\n\nDeveloper: {DEVELOPER}\nGitHub: {GITHUB}\nEmail: {EMAIL}\n© {YEAR}",
            "tray_enable": "Enable Firewall",
            "tray_disable": "Disable Firewall",
            "lang_btn": "🌐 EN/FA",
            "theme_btn_dark": "🌙 Dark",
            "theme_btn_light": "☀️ Light",
            "logging_btn": "📝 Log",
            "startup_btn": "🚀 Startup",
            "save_settings": "💾 Save",
            "settings_saved": "Settings saved!",
            "lang_changed": "Language changed to English",
            "theme_changed_dark": "Theme: Dark",
            "theme_changed_light": "Theme: Light",
        },
        "persian": {
            "title": APP_FULL_NAME,
            "status": "وضعیت فایروال",
            "on": "🟢 روشن",
            "off": "🔴 خاموش",
            "unknown": "⚠️ نامشخص",
            "turn_on": "فعال‌سازی فایروال",
            "turn_off": "غیرفعال‌سازی فایروال",
            "logs": "گزارش‌ها",
            "about": "درباره",
            "refresh": "بروزرسانی وضعیت",
            "clear": "پاک کردن گزارش",
            "exit": "خروج",
            "show": "نمایش پنجره",
            "hide": "مخفی کردن",
            "fw_status_tray": "فایروال: ",
            "admin_warn": "لطفاً با دسترسی مدیر اجرا کنید!",
            "already_on": "فایروال از قبل فعال است",
            "already_off": "فایروال از قبل غیرفعال است",
            "enabled": "فایروال با موفقیت فعال شد",
            "disabled": "فایروال با موفقیت غیرفعال شد",
            "failed": "عملیات ناموفق!",
            "cleared": "گزارش‌ها پاک شد",
            "confirm_exit": "آیا مطمئنید می‌خواهید خارج شوید؟",
            "about_text": f"{APP_FULL_NAME}\nنسخه {VERSION}\n\nتوسعه‌دهنده: {DEVELOPER}\nگیت‌هاب: {GITHUB}\nایمیل: {EMAIL}\n© {YEAR}",
            "tray_enable": "فعال‌سازی فایروال",
            "tray_disable": "غیرفعال‌سازی فایروال",
            "lang_btn": "🌐 FA/EN",
            "theme_btn_dark": "🌙 تیره",
            "theme_btn_light": "☀️ روشن",
            "logging_btn": "📝 لاگ",
            "startup_btn": "🚀 استارتاپ",
            "save_settings": "💾 ذخیره",
            "settings_saved": "تنظیمات ذخیره شد!",
            "lang_changed": "زبان به فارسی تغییر کرد",
            "theme_changed_dark": "تم: تیره",
            "theme_changed_light": "تم: روشن",
        }
    }
    
    def __init__(self, settings):
        self.settings = settings
    
    def t(self, key):
        lang = self.settings.get("language")
        return self.TEXTS.get(lang, self.TEXTS["english"]).get(key, key)


class Firewall:
    @staticmethod
    def is_admin():
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False
    
    @staticmethod
    def get_status():
        try:
            result = subprocess.run(
                ['netsh', 'advfirewall', 'show', 'allprofiles', 'state'],
                capture_output=True, text=True, encoding='utf-8',
                timeout=5, creationflags=subprocess.CREATE_NO_WINDOW
            )
            output = result.stdout.upper()
            if 'ON' in output and 'OFF' not in output:
                return True
            elif 'OFF' in output:
                return False
            return None
        except:
            return None
    
    @staticmethod
    def set_state(enable):
        state = 'on' if enable else 'off'
        try:
            result = subprocess.run(
                ['netsh', 'advfirewall', 'set', 'allprofiles', 'state', state],
                capture_output=True, text=True, encoding='utf-8',
                timeout=10, creationflags=subprocess.CREATE_NO_WINDOW
            )
            return result.returncode == 0
        except:
            return False


class Startup:
    @staticmethod
    def set(enable):
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0, winreg.KEY_SET_VALUE | winreg.KEY_QUERY_VALUE
            )
            if enable:
                if getattr(sys, 'frozen', False):
                    app_path = sys.executable
                else:
                    app_path = f'"{sys.executable}" "{os.path.abspath(sys.argv[0])}"'
                winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, app_path)
            else:
                try:
                    winreg.DeleteValue(key, APP_NAME)
                except:
                    pass
            winreg.CloseKey(key)
            return True
        except:
            return False
    
    @staticmethod
    def get():
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0, winreg.KEY_READ
            )
            try:
                winreg.QueryValueEx(key, APP_NAME)
                winreg.CloseKey(key)
                return True
            except:
                winreg.CloseKey(key)
                return False
        except:
            return False


class RaptorApp:
    """برنامه اصلی"""
    
    def __init__(self):
        self.settings = Settings()
        self.lang = Lang(self.settings)
        self.logger = Logger()
        self.tray_icon = None
        self.running = True
        self.current_status = None
        
        # Track toggle states
        self.logging_enabled = self.settings.get("logging_enabled")
        self.startup_enabled = Startup.get()
        
        # Create main window
        self.root = tk.Tk()
        self.root.title(self.lang.t("title"))
        self.root.geometry("550x580")
        self.root.minsize(500, 480)
        
        # Set icon
        self.set_icon()
        
        # Protocol for closing
        self.root.protocol("WM_DELETE_WINDOW", self.hide_window)
        
        # Build UI
        self.setup_ui()
        self.apply_theme()
        
        # Start status checker
        self.status_check()
        
        # Setup tray
        self.root.after(500, self.setup_tray)
        
        # Center window
        self.center_window()
        
        # Log
        self.logger.log("Application started", self.settings.get("logging_enabled"))
        self.add_log(f"🚀 {APP_NAME} v{VERSION} - Started")
        
        # Admin warning
        if not Firewall.is_admin():
            self.root.after(1500, self.show_admin_warning)
    
    def set_icon(self):
        try:
            if ICON_PATH.exists():
                self.root.iconbitmap(str(ICON_PATH))
        except:
            pass
    
    def center_window(self):
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() - w) // 2
        y = (self.root.winfo_screenheight() - h) // 2
        self.root.geometry(f"+{x}+{y}")
    
    def setup_ui(self):
        """Setup main UI"""
        # Clear existing widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        bg = self.get_bg_color()
        fg = self.get_fg_color()
        
        # Main container
        self.main_frame = tk.Frame(self.root, bg=bg, padx=15, pady=15)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(self.main_frame, text=APP_FULL_NAME,
                              font=("Segoe UI", 16, "bold"), bg=bg, fg=fg)
        title_label.pack(pady=(0, 5))
        
        version_label = tk.Label(self.main_frame, text=f"v{VERSION}",
                                font=("Segoe UI", 9), bg=bg, fg=fg)
        version_label.pack(pady=(0, 10))
        
        # Status Frame
        status_frame = tk.LabelFrame(self.main_frame, text=" " + self.lang.t("status") + " ",
                                    font=("Segoe UI", 11, "bold"),
                                    bg=bg, fg=fg,
                                    padx=15, pady=15,
                                    relief=tk.RIDGE, bd=2)
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.status_label = tk.Label(status_frame, text=self.lang.t("unknown"),
                                     font=("Segoe UI", 28, "bold"),
                                     bg=bg, fg="#FFFF00")
        self.status_label.pack(pady=10)
        
        # Buttons
        btn_frame = tk.Frame(status_frame, bg=bg)
        btn_frame.pack(fill=tk.X, pady=(0, 5))
        
        self.on_btn = tk.Button(btn_frame, text="🟢 " + self.lang.t("turn_on"),
                               command=self.enable_firewall,
                               font=("Segoe UI", 10, "bold"),
                               padx=15, pady=8, relief=tk.FLAT,
                               cursor="hand2")
        self.on_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.off_btn = tk.Button(btn_frame, text="🔴 " + self.lang.t("turn_off"),
                                command=self.disable_firewall,
                                font=("Segoe UI", 10, "bold"),
                                padx=15, pady=8, relief=tk.FLAT,
                                cursor="hand2")
        self.off_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))
        
        # Notebook (Tabs)
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Logs Tab
        logs_frame = tk.Frame(self.notebook, bg=bg, padx=10, pady=10)
        self.notebook.add(logs_frame, text="📋 " + self.lang.t("logs"))
        
        self.log_text = scrolledtext.ScrolledText(logs_frame, wrap=tk.WORD,
                                                   font=("Consolas", 9),
                                                   height=10)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # About Tab
        about_frame = tk.Frame(self.notebook, bg=bg, padx=20, pady=20)
        self.notebook.add(about_frame, text="ℹ️ " + self.lang.t("about"))
        
        about_label = tk.Label(about_frame, text=self.lang.t("about_text"),
                              font=("Segoe UI", 10), bg=bg, fg=fg,
                              justify=tk.CENTER)
        about_label.pack(expand=True)
        
        # ========== BOTTOM TOOLBAR ==========
        toolbar_frame = tk.Frame(self.main_frame, bg=bg, pady=5)
        toolbar_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Row 1: Action buttons
        action_row = tk.Frame(toolbar_frame, bg=bg)
        action_row.pack(fill=tk.X, pady=(0, 3))
        
        self.refresh_btn = tk.Button(action_row, text="🔄 " + self.lang.t("refresh"),
                                    command=self.status_check,
                                    font=("Segoe UI", 9), padx=10, pady=5,
                                    relief=tk.FLAT, cursor="hand2")
        self.refresh_btn.pack(side=tk.LEFT, padx=2)
        
        self.clear_btn = tk.Button(action_row, text="🗑️ " + self.lang.t("clear"),
                                  command=self.clear_logs,
                                  font=("Segoe UI", 9), padx=10, pady=5,
                                  relief=tk.FLAT, cursor="hand2")
        self.clear_btn.pack(side=tk.LEFT, padx=2)
        
        # Row 2: Settings toggle buttons
        settings_row = tk.Frame(toolbar_frame, bg=bg)
        settings_row.pack(fill=tk.X, pady=3)
        
        # Language toggle button
        self.lang_btn = tk.Button(settings_row, text=self.lang.t("lang_btn"),
                                  command=self.toggle_language,
                                  font=("Segoe UI", 9, "bold"), padx=10, pady=5,
                                  relief=tk.FLAT, cursor="hand2")
        self.lang_btn.pack(side=tk.LEFT, padx=2)
        
        # Theme toggle button
        current_theme = self.settings.get("theme")
        theme_text = self.lang.t("theme_btn_dark") if current_theme == "light" else self.lang.t("theme_btn_light")
        self.theme_btn = tk.Button(settings_row, text=theme_text,
                                   command=self.toggle_theme,
                                   font=("Segoe UI", 9, "bold"), padx=10, pady=5,
                                   relief=tk.FLAT, cursor="hand2")
        self.theme_btn.pack(side=tk.LEFT, padx=2)
        
        # Logging toggle button
        log_text_prefix = "📝"
        log_status = "✅" if self.logging_enabled else "❌"
        self.logging_btn = tk.Button(settings_row, text=f"{log_text_prefix} {self.lang.t('logging_btn')} {log_status}",
                                     command=self.toggle_logging,
                                     font=("Segoe UI", 9), padx=10, pady=5,
                                     relief=tk.FLAT, cursor="hand2")
        self.logging_btn.pack(side=tk.LEFT, padx=2)
        
        # Startup toggle button
        startup_text_prefix = "🚀"
        startup_status = "✅" if self.startup_enabled else "❌"
        self.startup_btn = tk.Button(settings_row, text=f"{startup_text_prefix} {self.lang.t('startup_btn')} {startup_status}",
                                     command=self.toggle_startup,
                                     font=("Segoe UI", 9), padx=10, pady=5,
                                     relief=tk.FLAT, cursor="hand2")
        self.startup_btn.pack(side=tk.LEFT, padx=2)
        
        # Save button
        self.save_btn = tk.Button(settings_row, text=self.lang.t("save_settings"),
                                  command=self.save_all_settings,
                                  font=("Segoe UI", 9, "bold"), padx=15, pady=5,
                                  relief=tk.FLAT, cursor="hand2")
        self.save_btn.pack(side=tk.RIGHT, padx=2)
        
        # Status indicator for save
        self.save_status_label = tk.Label(toolbar_frame, text="",
                                         font=("Segoe UI", 8), bg=bg, fg="#00FF00")
        self.save_status_label.pack(pady=(2, 0))
    
    def get_bg_color(self):
        return "#1E1E1E" if self.settings.get("theme") == "dark" else "#F0F0F0"
    
    def get_fg_color(self):
        return "#FF8C00" if self.settings.get("theme") == "dark" else "#333333"
    
    def toggle_language(self):
        """Toggle between English and Persian"""
        current = self.settings.get("language")
        new_lang = "persian" if current == "english" else "english"
        self.settings.set("language", new_lang)
        self.lang = Lang(self.settings)
        
        msg = "زبان به فارسی تغییر کرد" if new_lang == "persian" else "Language changed to English"
        self.add_log(f"🌐 {msg}")
        
        # Update all UI text
        self.rebuild_ui()
        self.update_tray_menu()
        self.show_save_status(self.lang.t("lang_changed"))
    
    def toggle_theme(self):
        """Toggle between dark and light theme"""
        current = self.settings.get("theme")
        new_theme = "light" if current == "dark" else "dark"
        self.settings.set("theme", new_theme)
        
        self.add_log(f"🎨 Theme: {new_theme}")
        self.rebuild_ui()
        self.update_tray_menu()
        
        msg = self.lang.t("theme_changed_dark") if new_theme == "dark" else self.lang.t("theme_changed_light")
        self.show_save_status(msg)
    
    def toggle_logging(self):
        """Toggle logging on/off"""
        self.logging_enabled = not self.logging_enabled
        
        status = "✅" if self.logging_enabled else "❌"
        self.logging_btn.configure(text=f"📝 {self.lang.t('logging_btn')} {status}")
        
        self.add_log(f"📝 Logging: {'Enabled' if self.logging_enabled else 'Disabled'}")
    
    def toggle_startup(self):
        """Toggle startup with Windows"""
        self.startup_enabled = not self.startup_enabled
        
        status = "✅" if self.startup_enabled else "❌"
        self.startup_btn.configure(text=f"🚀 {self.lang.t('startup_btn')} {status}")
        
        self.add_log(f"🚀 Startup: {'Enabled' if self.startup_enabled else 'Disabled'}")
    
    def save_all_settings(self):
        """Save all settings permanently"""
        self.settings.set("logging_enabled", self.logging_enabled)
        self.settings.set("start_with_windows", self.startup_enabled)
        Startup.set(self.startup_enabled)
        
        self.logger.log("Settings saved", self.settings.get("logging_enabled"))
        self.add_log(f"💾 {self.lang.t('settings_saved')}")
        self.show_save_status(self.lang.t("settings_saved"))
    
    def show_save_status(self, message):
        """Show temporary save status"""
        self.save_status_label.configure(text=f"✅ {message}")
        self.root.after(3000, lambda: self.save_status_label.configure(text=""))
    
    def rebuild_ui(self):
        """Rebuild UI after settings change"""
        self.setup_ui()
        self.apply_theme()
        self.status_check()
    
    def apply_theme(self):
        """Apply theme to all widgets"""
        theme = self.settings.get("theme")
        
        if theme == "dark":
            bg = "#1E1E1E"
            fg = "#FF8C00"
            
            self.root.configure(bg=bg)
            
            # Style buttons
            button_style = {
                "bg": "#2D2D2D",
                "fg": "#FF8C00",
                "activebackground": "#FF8C00",
                "activeforeground": "#1E1E1E"
            }
            
            for btn in [self.on_btn, self.off_btn, self.refresh_btn, 
                       self.clear_btn, self.lang_btn, self.theme_btn,
                       self.logging_btn, self.startup_btn]:
                btn.configure(**button_style)
            
            # Save button special style
            self.save_btn.configure(
                bg="#FF8C00",
                fg="#1E1E1E",
                activebackground="#FFA500",
                activeforeground="#1E1E1E"
            )
            
            # Log text
            self.log_text.configure(bg="#252525", fg=fg, insertbackground=fg)
            
            # Notebook style
            style = ttk.Style()
            style.theme_use("clam")
            style.configure("TNotebook", background=bg, bordercolor="#FF8C00")
            style.configure("TNotebook.Tab", background="#2D2D2D",
                          foreground=fg, padding=[15, 8])
            style.map("TNotebook.Tab",
                     background=[("selected", "#FF8C00")],
                     foreground=[("selected", "#1E1E1E")])
        else:
            bg = "#F0F0F0"
            fg = "#333333"
            
            self.root.configure(bg=bg)
            
            # Light button style
            button_style = {
                "bg": "#FFFFFF",
                "fg": "#0078D4",
                "activebackground": "#0078D4",
                "activeforeground": "#FFFFFF"
            }
            
            for btn in [self.on_btn, self.off_btn, self.refresh_btn, 
                       self.clear_btn, self.lang_btn, self.theme_btn,
                       self.logging_btn, self.startup_btn]:
                btn.configure(**button_style)
            
            self.save_btn.configure(
                bg="#0078D4",
                fg="#FFFFFF",
                activebackground="#005A9E",
                activeforeground="#FFFFFF"
            )
            
            self.log_text.configure(bg="white", fg="black", insertbackground="black")
            
            style = ttk.Style()
            style.theme_use("vista")
    
    def update_tray_menu(self):
        """Update tray menu"""
        if self.tray_icon:
            status_text = self.lang.t("fw_status_tray")
            if self.current_status is True:
                status_text += self.lang.t("on")
            elif self.current_status is False:
                status_text += self.lang.t("off")
            else:
                status_text += self.lang.t("unknown")
            
            menu = pystray.Menu(
                pystray.MenuItem(status_text, None, enabled=False),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(self.lang.t("tray_enable"), self._tray_enable_firewall),
                pystray.MenuItem(self.lang.t("tray_disable"), self._tray_disable_firewall),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(self.lang.t("show"), self.show_window),
                pystray.MenuItem(self.lang.t("hide"), self.hide_window),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(self.lang.t("exit"), self.quit_app)
            )
            
            self.tray_icon.menu = menu
            self.tray_icon.update_menu()
    
    def setup_tray(self):
        """Setup system tray icon"""
        try:
            image = Image.new('RGB', (64, 64), color='#1E1E1E')
            draw = ImageDraw.Draw(image)
            draw.polygon([(32, 4), (56, 16), (56, 40), (32, 60), (8, 40), (8, 16)], 
                        fill='#FF8C00', outline='#FFA500')
            draw.text((22, 22), "FW", fill='#1E1E1E')
            
            status_text = self.lang.t("fw_status_tray") + self.lang.t("unknown")
            
            menu = pystray.Menu(
                pystray.MenuItem(status_text, None, enabled=False),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(self.lang.t("tray_enable"), self._tray_enable_firewall),
                pystray.MenuItem(self.lang.t("tray_disable"), self._tray_disable_firewall),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(self.lang.t("show"), self.show_window),
                pystray.MenuItem(self.lang.t("hide"), self.hide_window),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(self.lang.t("exit"), self.quit_app)
            )
            
            self.tray_icon = pystray.Icon(
                APP_NAME,
                image,
                APP_NAME,
                menu
            )
            
            tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
            tray_thread.start()
        except Exception as e:
            print(f"Tray setup error: {e}")
    
    def _tray_enable_firewall(self):
        self.root.after(0, self.enable_firewall)
    
    def _tray_disable_firewall(self):
        self.root.after(0, self.disable_firewall)
    
    def status_check(self):
        """Check firewall status"""
        def check():
            status = Firewall.get_status()
            self.root.after(0, lambda: self.update_status_display(status))
        
        thread = threading.Thread(target=check, daemon=True)
        thread.start()
        
        self.root.after(3000, self.status_check)
    
    def update_status_display(self, status):
        """Update status display"""
        self.current_status = status
        
        bg = self.get_bg_color()
        
        if status is True:
            self.status_label.configure(text=self.lang.t("on"), fg="#00FF00", bg=bg)
            window_title = f"{APP_FULL_NAME} - Firewall: ON"
        elif status is False:
            self.status_label.configure(text=self.lang.t("off"), fg="#FF4444", bg=bg)
            window_title = f"{APP_FULL_NAME} - Firewall: OFF"
        else:
            self.status_label.configure(text=self.lang.t("unknown"), fg="#FFFF00", bg=bg)
            window_title = f"{APP_FULL_NAME} - Firewall: UNKNOWN"
        
        self.root.title(window_title)
        self.update_tray_menu()
    
    def enable_firewall(self):
        if not Firewall.is_admin():
            self.show_admin_warning()
            return
        
        if Firewall.get_status() is True:
            messagebox.showinfo(APP_NAME, self.lang.t("already_on"))
            return
        
        def do_enable():
            success = Firewall.set_state(True)
            self.root.after(0, lambda: self._operation_done(success, "enabled"))
        
        thread = threading.Thread(target=do_enable, daemon=True)
        thread.start()
    
    def disable_firewall(self):
        if not Firewall.is_admin():
            self.show_admin_warning()
            return
        
        if Firewall.get_status() is False:
            messagebox.showinfo(APP_NAME, self.lang.t("already_off"))
            return
        
        def do_disable():
            success = Firewall.set_state(False)
            self.root.after(0, lambda: self._operation_done(success, "disabled"))
        
        thread = threading.Thread(target=do_disable, daemon=True)
        thread.start()
    
    def _operation_done(self, success, operation):
        if success:
            msg = self.lang.t(operation)
            emoji = "✅" if operation == "enabled" else "⛔"
            self.logger.log(f"Firewall {operation}", self.settings.get("logging_enabled"))
            self.add_log(f"{emoji} {msg}")
            messagebox.showinfo(APP_NAME, msg)
        else:
            msg = self.lang.t("failed")
            self.add_log(f"❌ {msg}")
            messagebox.showerror(APP_NAME, msg)
        
        self.status_check()
        self.update_tray_menu()
    
    def add_log(self, message):
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
    
    def clear_logs(self):
        self.log_text.delete(1.0, tk.END)
        self.add_log(f"🗑️ {self.lang.t('cleared')}")
    
    def show_admin_warning(self):
        messagebox.showwarning(APP_NAME, self.lang.t("admin_warn"))
        self.add_log("⚠️ Admin privileges required")
    
    def show_window(self):
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
    
    def hide_window(self):
        self.root.withdraw()
    
    def quit_app(self):
        if messagebox.askyesno(APP_NAME, self.lang.t("confirm_exit")):
            self.running = False
            self.logger.log("Application closed", self.settings.get("logging_enabled"))
            if self.tray_icon:
                self.tray_icon.stop()
            self.root.destroy()
    
    def run(self):
        self.root.mainloop()


def main():
    if sys.platform == 'win32':
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
                f'{DEVELOPER}.{APP_NAME}.{VERSION}')
        except:
            pass
    
    app = RaptorApp()
    app.run()


if __name__ == "__main__":
    main()