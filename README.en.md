<div align="center">

# AUTOMATED SYSTEM «TESTCASE»

#### A test-case management system for automating the software testing process

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![SQLite](https://img.shields.io/badge/DB-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-orange?style=for-the-badge)

**🇷🇺 [Русский](./README.md)** &nbsp;•&nbsp; **🇬🇧 [English](./README.en.md)**

</div>

---

> 🎓 **Diploma project**: a test-case management system for automating the software testing process

<br>

## 📋 Table of Contents

- [🧪 About](#-about)
- [🎯 Relevance](#-relevance)
- [🛠️ Tech Stack](#️-tech-stack)
- [📁 Project Structure](#-project-structure)
- [⚙️ Installation & Usage](#️-installation--usage)
- [📸 Screenshots](#-screenshots)
- [📊 Diagrams](#-diagrams)
- [📚 Documentation](#-documentation)

<br>

## 🧪 About

Software testing is a key part of the development process, ensuring the quality and reliability of software products. One of the main tools used in this process is the **test case** — a structured document describing the steps, expected results, and procedure for verifying a program's functionality.

**Automated system «TestCase»** is a desktop application for creating, storing, and managing test cases. It:

- lets testers work with test cases without needing to fully study the project documentation
- reduces discrepancies when tests are executed by different testers
- speeds up the testing process by reusing already prepared test cases
- supports exporting test cases to Word documents

<br>

## 🎯 Relevance

The relevance of the "Automated system «TestCase»" topic stems from the need to improve the software development process by introducing tools that automate test management. The «TestCase» system is an effective tool for tracking the testing stage and managing test cases, which improves software quality and speeds up development.

<br>

## 🛠️ Tech Stack

The system was developed in **Python 3.10** using the standard **IDLE** environment. Libraries and modules used:

| Library / module | Purpose |
|---|---|
| 🖼️ `PyQt5` | Graphical interface (built with Qt Designer 5) |
| 🗄️ `sqlite3` | Local database handling |
| 📄 `python-docx` | Generating and editing Word documents |
| 🕒 `datetime` | Date and time handling |
| ⚙️ `sys`, `os` | OS and file system interaction |

**SQLite** is used as the built-in relational database for data storage 🗃️

<br>

## 📁 Project Structure

<details>
<summary><b>📂 Expand project tree</b></summary>

```
automated-system-testcase/
├── 📂 database/
│   ├── 🖼️ image/
│   ├── 🗄️ tc_database.db
│   └── 🐍 tc_database.py
├── 📂 languages/
│   └── 🐍 tc_language.py
├── 📂 modules/
│   ├── 🐍 aside_actions.py
│   ├── 🐍 body_actions.py
│   └── 🐍 menu_actions.py
├── 📂 resources/
│   ├── activity.ico
│   ├── 🐍 tc_resources.py
│   ├── tc_resources.qrc
│   ├── 📕 user manual en.pdf
│   ├── 📗 user manual ru.pdf
│   ├── 📂 icons 24px/
│   └── 📂 algorithms/
│       ├── 🐍 analyze.py
│       ├── 🐍 code_1.py
│       ├── 🐍 code_2.py
│       ├── 🐍 code_3.py
│       ├── 🐍 code_4.py
│       ├── 🐍 code_5.py
│       ├── 🐍 code_6.py
│       └── 📄 code_7 kotlin.txt
├── 📂 themes/
│   └── 🐍 tc_theme.py
├── 📂 ui/
│   ├── 🐍 tc_auth.py
│   ├── tc_auth.ui
│   ├── 🐍 tc_interface.py
│   └── tc_interface.ui
├── 📸 screenshots/
│   ├── admin.png
│   ├── algorithm.png
│   ├── groups.png
│   ├── login.png
│   ├── main_window.png
│   └── testcases.png
├── 📊 diagrams/
│   ├── software product.drawio
│   ├── 📂 software product/
│   │   ├── 🖼️ class diagram.jpg
│   │   ├── 🖼️ sequence diagram — 0. authentication.jpg
│   │   ├── 🖼️ sequence diagram — 1. testing groups.jpg
│   │   ├── 🖼️ sequence diagram — 2. test cases.jpg
│   │   ├── 🖼️ sequence diagram — 4. algorithm.jpg
│   │   ├── 🖼️ sequence diagram — 5. administration.jpg
│   │   └── 🖼️ sequence diagram.jpg
│   ├── 📂 the database/
│   │   ├── 🖼️ er diagram.jpg
│   │   └── 🖼️ infological diagram.jpg
│   └── 📂 the development model/
│       └── 🖼️ сascade-iterative model.jpg
├── 🐍 tc_auth.py
└── 🐍 tc_main.py
```

</details>

<br>

## ⚙️ Installation & Usage

<details>
<summary><b>🚀 Expand installation guide</b></summary>

<br>

**1. Clone the repository:**
```bash
git clone https://github.com/<your-username>/automated-system-testcase.git
cd automated-system-testcase
```

**2. Create and activate a virtual environment:**
```bash
python -m venv venv
```
```bash
# Windows
venv\Scripts\activate
```
```bash
# Linux / macOS
source venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

**4. Run the application:**
```bash
python tc_main.py
```

</details>

<br>

## 📸 Screenshots

<details>
<summary><b>🖼️ Expand application screenshots</b></summary>

<div align="center">

#### 🔐 Authentication & Registration
<img src="./screenshots/login.png" width="480" alt="Login window"><br><br>

#### 🏠 Main Application Window
<img src="./screenshots/main_window.png" width="480" alt="Main window"><br><br>

<table>
  <tr>
    <td align="center" width="50%">
      <b>👥 Testing Groups</b><br><br>
      <img src="./screenshots/groups.png" width="320" alt="Testing groups">
    </td>
    <td align="center" width="50%">
      <b>🗂️ Test Cases</b><br><br>
      <img src="./screenshots/testcases.png" width="320" alt="Test cases">
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>📈 Algorithm Complexity Evaluation</b><br><br>
      <img src="./screenshots/algorithm.png" width="320" alt="Algorithm complexity evaluation">
    </td>
    <td align="center" width="50%">
      <b>🛡️ Administration</b><br><br>
      <img src="./screenshots/admin.png" width="320" alt="Administration">
    </td>
  </tr>
</table>

</div>

</details>

<br>

## 📊 Diagrams

Project diagrams (class diagram, sequence diagrams, ER diagram, infological diagram, cascade-iterative development model) are located in the [`diagrams/`](./diagrams) folder

<br>

## 📚 Documentation

The user manual is available in the `resources/` folder:
- 📗 [`resources/user manual ru.pdf`](./resources/user%20manual%20ru.pdf)
- 📕 [`resources/user manual en.pdf`](./resources/user%20manual%20en.pdf)

<br>

---

<div align="center">

*This project is distributed under the **MIT** license (see the [LICENSE](./LICENSE) file)<br>© Dmitriev Corporation, 2025*

</div>
