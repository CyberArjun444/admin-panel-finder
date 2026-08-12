🔎 Admin Panel Finder — CMDLine

A lightweight Python command-line tool for checking a website for a predefined list of commonly used administrative, login, dashboard, and management paths.

Built for educational purposes, CTFs, local labs, and authorized security testing.

---

⚡ Features

- 🐍 Written entirely in Python
- 💻 Simple command-line interface
- 🔍 Checks 25+ common web paths
- 🌐 Supports HTTP and HTTPS
- ⚡ Lightweight and easy to run
- ⏱️ Configurable request timeout
- 📊 Displays HTTP status codes
- 🔗 Supports both command-line and interactive URL input
- 🛑 Handles connection errors and "Ctrl+C" interruption

---

📸 Example

============================================================
🔍 ADMIN PANEL FINDER - EDUCATIONAL PURPOSES ONLY
============================================================
Target: https://example.com
Scanning 26 common paths...

❌ Not found: https://example.com/admin (Status: 404)
❌ Not found: https://example.com/administrator (Status: 404)
✅ FOUND: https://example.com/login (Status: 200)
❌ Not found: https://example.com/dashboard (Status: 404)

============================================================
✅ Found 1 potential admin panels:
   - https://example.com/login
============================================================

⚠️  REMINDER: Only use this on YOUR OWN sites.
   Unauthorized scanning is ILLEGAL.

«Note: A "FOUND" result does not necessarily mean an admin panel exists. A server may return "200", "301", "302", "401", or "403" for many different reasons.»

---

📋 Paths Checked

The current version checks paths including:

admin
administrator
login
wp-admin
admin/login
admin.php
dashboard
cpanel
adminarea
admincp
adminpanel
siteadmin
administrator/login
manage
backend
controlpanel
sysadmin
staff
root
webadmin
secure
panel
auth
signin
logon

The list can be modified directly in the Python source.

---

🛠️ Requirements

- Python 3.8+
- "requests"

Install the dependency:

pip install requests

Or:

python -m pip install requests

---

📥 Installation

Clone the repository:

git clone https://github.com/CyberArjun444/admin-panel-finder-cmdline.git

Enter the directory:

cd admin-panel-finder-cmdline

Install dependencies:

pip install requests

---

▶️ Usage

Interactive mode

Run:

python admin_panel_finder.py

Then enter the target URL:

Enter the target URL (e.g., http://example.com): https://example.com

---

Command-line mode

You can also provide the URL directly:

python admin_panel_finder.py https://example.com

If a protocol is not provided, the program automatically adds:

http://

For example:

python admin_panel_finder.py example.com

---

⚙️ Configuration

The request timeout can be changed in the source code:

TIMEOUT = 5

For example:

TIMEOUT = 10

You can also add or remove paths from:

ADMIN_PATHS = [
    "admin",
    "administrator",
    "login",
    "dashboard",
]

---

📊 HTTP Status Handling

The program currently considers these HTTP responses as potentially interesting:

Status| Meaning
"200"| OK
"301"| Permanent Redirect
"302"| Temporary Redirect
"401"| Unauthorized
"403"| Forbidden

Other status codes are displayed as Not found.

Important

A status code alone cannot prove that an administrative panel exists.

For example:

403 Forbidden

could indicate that a resource exists but access is restricted.

Likewise:

200 OK

could simply be a normal webpage or a custom error page.

---

📁 Project Structure

admin-panel-finder-cmdline/
│
├── admin_panel_finder.py
├── README.md
├── requirements.txt
└── LICENSE

---

🧪 Safe Testing

For learning and development, test the tool against systems you control.

For example:

http://127.0.0.1:5000

You can also use your own development server or an intentionally vulnerable security-testing environment.

---

🔐 Responsible Use

This project is intended for:

- 🎓 Educational learning
- 🧪 Local development
- 🏴 CTF environments
- 🔐 Authorized penetration testing
- 🛡️ Security research on systems you own
- 🌐 Testing your own web applications

❌ Do not use this tool to scan:

- Websites without permission
- Third-party servers
- Networks you do not own
- Services where scanning is prohibited
- Systems for unauthorized access

Always obtain permission before testing a target.

---

🚀 Roadmap

Possible future improvements:

- [ ] Custom wordlist support
- [ ] "--timeout" command-line option
- [ ] "--threads" option
- [ ] JSON output
- [ ] TXT report generation
- [ ] Progress bar
- [ ] Custom HTTP headers
- [ ] User-Agent configuration
- [ ] Better false-positive detection
- [ ] Response-title detection
- [ ] Redirect analysis
- [ ] HTTPS certificate information
- [ ] Improved command-line arguments

---

🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Clone your fork

git clone https://github.com/YOUR-USERNAME/admin-panel-finder-cmdline.git

3. Create a branch

git checkout -b feature/improvement

4. Make your changes

5. Commit

git commit -m "Add improvement"

6. Push

git push origin feature/improvement

Then open a Pull Request.

---

⭐ Support

If you find this project useful, consider giving the repository a ⭐ Star.

You can also:

- 🐛 Report bugs
- 💡 Suggest features
- 🔧 Submit improvements
- 🤝 Contribute

---

👨‍💻 Author

CyberArjun444

GitHub: "@CyberArjun444" (https://github.com/CyberArjun444)

---

⚠️ Disclaimer

This software is provided for educational and authorized security-testing purposes only.

The author does not encourage or support unauthorized scanning, intrusion, exploitation, or access to systems that you do not own or have explicit permission to test.

Use responsibly. You are responsible for your own actions.

---

📜 License

See the ""LICENSE"" (LICENSE) file for license information.
