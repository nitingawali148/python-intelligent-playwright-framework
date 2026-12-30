# Playwright Framework - All Commands from Scratch

This guide provides every command you need, from creating a virtual environment to running tests. Commands are shown for **Windows (PowerShell)** and **Mac/Linux (Terminal)**.

---

## 1. Open Terminal in Project Folder

### Windows (PowerShell)
```powershell
cd "D:\POC\1.Python-Based Intelligent Playwright Framework\python-playwright-intelligent-framework"
```

### Mac / Linux
```bash
cd "/path/to/python-playwright-intelligent-framework"
```

---

## 2. Check Python Installation

### Windows
```powershell
python --version
```
or
```powershell
py --version
```

### Mac / Linux
```bash
python3 --version
```

---

## 3. Create Virtual Environment

### Windows
```powershell
python -m venv venv
```

### Mac / Linux
```bash
python3 -m venv venv
```

> This creates a folder named `venv` containing an isolated Python installation.

---

## 4. Activate Virtual Environment

### Windows (PowerShell)
```powershell
.\venv\Scripts\Activate.ps1
```

### Windows (Command Prompt)
```cmd
venv\Scripts\activate.bat
```

### Mac / Linux
```bash
source venv/bin/activate
```

> You will see `(venv)` at the start of your terminal prompt when activated.

---

## 5. Upgrade pip (Recommended)

### Windows / Mac / Linux
```bash
python -m pip install --upgrade pip
```

---

## 6. Install Project Dependencies

```bash
pip install -r requirements.txt
```

> `requirements.txt` contains: `playwright`, `pytest`, `pytest-playwright`, `python-dotenv`

---

## 7. Install Playwright Browsers

```bash
playwright install chromium
```

To install all browsers (Chromium, Firefox, WebKit):
```bash
playwright install
```

To install with system dependencies (Linux only):
```bash
playwright install --with-deps
```

---

## 8. Set Up Environment File

### Windows
```powershell
copy .env.example .env
```

### Mac / Linux
```bash
cp .env.example .env
```

Then open `.env` in a text editor and fill in your values:
```
BASE_URL=https://opensource-demo.orangehrmlive.com
BROWSER=chromium
HEADLESS=true
TIMEOUT=30000
API_BASE_URL=https://reqres.in/api
USERNAME=Admin
PASSWORD=admin123
```

---

## 9. Run Tests

### Run all tests
```bash
pytest
```

### Run with verbose output
```bash
pytest -v
```

### Run only UI tests
```bash
pytest tests/ui
```

### Run only API tests
```bash
pytest tests/api
```

### Run only E2E tests
```bash
pytest tests/e2e
```

### Run a specific test file
```bash
pytest tests/ui/test_login.py
```

### Run a specific test
```bash
pytest tests/ui/test_login.py::TestLogin::test_valid_login
```

### Run tests headed (browser visible)
```bash
pytest -v --headed
```

---

## 10. Collect Tests Without Running

```bash
pytest --collect-only -q
```

---

## 11. Generate HTML Report (if pytest-html installed)

First install:
```bash
pip install pytest-html
```

Then run:
```bash
pytest --html=reports/html/report.html --self-contained-html
```

---

## 12. Deactivate Virtual Environment

### Windows / Mac / Linux
```bash
deactivate
```

---

## 13. Complete Workflow (Copy-Paste for Windows)

```powershell
# 1. Go to project folder
cd "D:\POC\1.Python-Based Intelligent Playwright Framework\python-playwright-intelligent-framework"

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 4. Upgrade pip
python -m pip install --upgrade pip

# 5. Install dependencies
pip install -r requirements.txt

# 6. Install Playwright browser
playwright install chromium

# 7. Setup .env file
copy .env.example .env

# 8. Run all tests
pytest -v
```

---

## 14. Complete Workflow (Copy-Paste for Mac / Linux)

```bash
# 1. Go to project folder
cd "/path/to/python-playwright-intelligent-framework"

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Upgrade pip
python3 -m pip install --upgrade pip

# 5. Install dependencies
pip install -r requirements.txt

# 6. Install Playwright browser
playwright install chromium

# 7. Setup .env file
cp .env.example .env

# 8. Run all tests
pytest -v
```

---

## 15. Useful Troubleshooting Commands

### Check installed packages
```bash
pip list
```

### Check Playwright version
```bash
playwright --version
```

### Reinstall Playwright browsers
```bash
playwright install --force chromium
```

### Uninstall virtual environment (delete venv folder)

#### Windows
```powershell
Remove-Item -Recurse -Force venv
```

#### Mac / Linux
```bash
rm -rf venv
```

---

## Quick Reference Table

| Task | Windows Command | Mac / Linux Command |
|------|----------------|---------------------|
| Go to project | `cd "path"` | `cd "/path"` |
| Create venv | `python -m venv venv` | `python3 -m venv venv` |
| Activate venv | `.\venv\Scripts\Activate.ps1` | `source venv/bin/activate` |
| Upgrade pip | `python -m pip install --upgrade pip` | `python3 -m pip install --upgrade pip` |
| Install deps | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Install browser | `playwright install chromium` | `playwright install chromium` |
| Copy env | `copy .env.example .env` | `cp .env.example .env` |
| Run tests | `pytest -v` | `pytest -v` |
| Deactivate | `deactivate` | `deactivate` |
