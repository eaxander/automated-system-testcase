<div align="center">

# АВТОМАТИЗИРОВАННАЯ СИСТЕМА «ТЕСТ-КЕЙС»

#### Система управления тест-кейсами для автоматизации процесса тестирования программного обеспечения

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![SQLite](https://img.shields.io/badge/DB-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-orange?style=for-the-badge)

**🇷🇺 [Русский](./README.md)** &nbsp;•&nbsp; **🇬🇧 [English](./README.en.md)**

</div>

---

> 🎓 **Дипломная работа**: система управления тест-кейсами для автоматизации процесса тестирования программного обеспечения

<br>

## 📋 Содержание

- [🧪 О проекте](#-о-проекте)
- [🎯 Актуальность](#-актуальность)
- [🛠️ Технологии](#️-технологии)
- [📁 Структура проекта](#-структура-проекта)
- [⚙️ Установка и запуск](#️-установка-и-запуск)
- [📸 Скриншоты](#-скриншоты)
- [📊 Диаграммы](#-диаграммы)
- [📚 Документация](#-документация)

<br>

## 🧪 О проекте

Тестирование программного обеспечения — важная часть процесса разработки, которая обеспечивает качество и надёжность программных продуктов. Одним из основных инструментов в этом процессе является **тест-кейс** — структурированный документ, описывающий шаги, ожидаемые результаты и порядок проверки функциональности программы.

**Автоматизированная система «Тест-кейс»** — десктопное приложение для создания, хранения и управления тест-кейсами, которое:

- позволяет тестировщикам работать с тест-кейсами без необходимости полного погружения в документацию проекта
- сокращает расхождения при выполнении тестов разными тестировщиками
- ускоряет процесс тестирования за счёт повторного использования готовых тест-кейсов
- поддерживает экспорт тест-кейсов в документы Word

<br>

## 🎯 Актуальность

Актуальность темы обусловлена необходимостью улучшения процесса разработки программного обеспечения путём внедрения инструментов, автоматизирующих управление тестированием. Система «Тест-кейс» — эффективное средство для отслеживания этапов тестирования и управления тест-кейсами, что повышает качество разрабатываемого ПО и ускоряет его разработку.

<br>

## 🛠️ Технологии

Разработка велась на **Python 3.10** в среде **IDLE**. Используемые модули и библиотеки:

| Библиотека / модуль | Назначение |
|---|---|
| 🖼️ `PyQt5` | Графический интерфейс (создан в Qt Designer 5) |
| 🗄️ `sqlite3` | Работа с локальной базой данных |
| 📄 `python-docx` | Генерация и редактирование документов Word |
| 🕒 `datetime` | Работа с датами и временем |
| ⚙️ `sys`, `os` | Взаимодействие с операционной системой и файловой системой |

В качестве хранилища данных используется встроенная реляционная база данных **SQLite** 🗃️

<br>

## 📁 Структура проекта

<details>
<summary><b>📂 Развернуть дерево проекта</b></summary>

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

## ⚙️ Установка и запуск

<details>
<summary><b>🚀 Развернуть инструкцию по установке</b></summary>

<br>

**1. Клонируйте репозиторий:**
```bash
git clone https://github.com/<your-username>/automated-system-testcase.git
cd automated-system-testcase
```

**2. Создайте и активируйте виртуальное окружение:**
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

**3. Установите зависимости:**
```bash
pip install -r requirements.txt
```

**4. Запустите приложение:**
```bash
python tc_main.py
```

</details>

<br>

## 📸 Скриншоты

<details>
<summary><b>🖼️ Развернуть скриншоты приложения</b></summary>

<div align="center">

#### 🔐 Авторизация и регистрация
<img src="./screenshots/login.png" width="480" alt="Окно авторизации"><br><br>

#### 🏠 Главное окно приложения
<img src="./screenshots/main_window.png" width="480" alt="Главное окно"><br><br>

<table>
  <tr>
    <td align="center" width="50%">
      <b>👥 Группы тестирования</b><br><br>
      <img src="./screenshots/groups.png" width="320" alt="Группы тестирования">
    </td>
    <td align="center" width="50%">
      <b>🗂️ Тест-кейсы</b><br><br>
      <img src="./screenshots/testcases.png" width="320" alt="Тест-кейсы">
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <b>📈 Оценка сложности алгоритма</b><br><br>
      <img src="./screenshots/algorithm.png" width="320" alt="Оценка сложности алгоритма">
    </td>
    <td align="center" width="50%">
      <b>🛡️ Администрирование</b><br><br>
      <img src="./screenshots/admin.png" width="320" alt="Администрирование">
    </td>
  </tr>
</table>

</div>

</details>

<br>

## 📊 Диаграммы

Диаграммы проекта (диаграмма классов, диаграммы последовательностей, ER-диаграмма, инфологическая диаграмма, каскадно-итерационная модель разработки) находятся в папке [`diagrams/`](./diagrams)

<br>

## 📚 Документация

Руководство пользователя доступно в папке `resources/`:
- 📗 [`resources/user manual ru.pdf`](./resources/user%20manual%20ru.pdf)
- 📕 [`resources/user manual en.pdf`](./resources/user%20manual%20en.pdf)

<br>

---

<div align="center">

*Проект распространяется на условиях лицензии **MIT** (см. файл [LICENSE](./LICENSE))<br>© Dmitriev Corporation, 2025*

</div>
