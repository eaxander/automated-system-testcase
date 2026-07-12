#! Подключение модулей, библиотек и сторонних файлов
from PyQt5 import QtCore, QtGui, QtWidgets #! Для создания пользовательского интерфейса
from ui.tc_auth import Ui_TCAuth           #! Подключение интерфейса
import sys     #! Для взаимодействия с системой
import sqlite3 #! Для взаимодействия с базой данных


#! Основной класс приложения
class TCAuth(QtWidgets.QMainWindow):
    def __init__(self):
        #! Инициализация интерфейса
        super(TCAuth, self).__init__()
        self.ui = Ui_TCAuth()
        self.ui.setupUi(self)
        
        # Инициализация параметров приложения
        self.db_path = r"database\tc_database.db" # Путь к файлу базы данных
        self.language = "English"                 # Язык по умолчанию
        self.initial_setup()  # Первоначальные настройки приложения

    #! Основная инициализация интерфейса
    def initial_setup(self):
        # Подключение элементов интерфейса, валидаторов и сигналов
        self._setup_ui_elements()
        self._setup_validators()
        self._connect_signals()

    #! Подключение сигналов к слотам
    def _connect_signals(self):
        # Подключение кнопки переключения режима отображения пароля
        self.ui.aut_btn_toggle_password.clicked.connect(self.toggle_password)
        # Подключение кнопок справки по требованиям к имени и паролю
        self.ui.reg_btn_name_help.clicked.connect(self.open_reference_name)
        self.ui.reg_btn_password_help.clicked.connect(self.open_reference_password)
        # Подключение кнопок входа и регистрации
        self.ui.aut_btn_logIn.clicked.connect(self.authorization)
        self.ui.aut_btn_createAcct.clicked.connect(self.open_registration)
        self.ui.reg_btn_createAcct.clicked.connect(self.registration)
        # Подключение кнопки перехода с регистрации к входу (передача пустых строк)
        self.ui.reg_btn_haveAcct.clicked.connect(lambda: self.open_authorization("", ""))
        # Подключение кнопки смены языка
        self.ui.top_btn_lang.clicked.connect(self.change_language)

    #! Настройка основных элементов интерфейса
    def _setup_ui_elements(self):
        # Формирование списков полей для ввода имени и пароля
        self.le_name = [self.ui.aut_le_name, self.ui.reg_le_name]
        self.le_pass = [self.ui.aut_le_password, self.ui.reg_le_password]
        
        # Установка максимальной длины ввода для всех полей (25 символов)
        for le in self.le_name + self.le_pass:
            le.setMaxLength(25)
        
        # Установка страницы по умолчанию и заголовка
        self.ui.mid_swget.setCurrentIndex(0)
        self.ui.top_lb_title.setText("Authorization")
        
        # Подключение иконок для полей ввода
        icon_user = QtGui.QIcon(":/dark/icons 24px/dark/dark user.svg")
        icon_lock = QtGui.QIcon(":/dark/icons 24px/dark/dark lock.svg")
        
        # Добавление иконки пользователя для полей ввода имени
        for le in self.le_name:
            le.addAction(QtWidgets.QAction(icon_user, "", le), QtWidgets.QLineEdit.LeadingPosition)
        # Добавление иконки замка для полей ввода пароля
        for le in self.le_pass:
            le.addAction(QtWidgets.QAction(icon_lock, "", le), QtWidgets.QLineEdit.LeadingPosition)

    #! Установка валидаторов для полей ввода
    def _setup_validators(self):
        # Создание валидатора для имени (разрешены цифры и латинские буквы)
        name_validator = QtGui.QRegExpValidator(QtCore.QRegExp(r"[0-9A-Za-z]+"))
        # Создание валидатора для пароля (разрешены цифры, латинские буквы и специальные символы)
        password_validator = QtGui.QRegExpValidator(QtCore.QRegExp(r"[0-9A-Za-z!?@#$%+-_]+"))
        
        # Применение валидатора для всех полей ввода имени
        for le in self.le_name:
            le.setValidator(name_validator)
        # Применение валидатора для всех полей ввода пароля
        for le in self.le_pass:
            le.setValidator(password_validator)


    #! Переключение режима отображения пароля
    def toggle_password(self):
        # Получаем кнопку, вызвавшую сигнал
        btn = self.sender()
        # Определяем, отображается ли пароль (на основе текста кнопки)
        is_showing = btn.text() in ["Show password", "Показать пароль"]
        # Выбираем режим отображения для полей пароля
        echo_mode = QtWidgets.QLineEdit.Normal if is_showing else QtWidgets.QLineEdit.Password
        for le in self.le_pass:
            le.setEchoMode(echo_mode)
        # Словарь с метками для переключения текста кнопки в зависимости от языка
        labels = {
            "English": ("Show password", "Hide password"),
            "Russian": ("Показать пароль", "Скрыть пароль")
        }
        show_text, hide_text = labels.get(self.language, ("Show", "Hide"))
        # Устанавливаем новый текст на кнопке
        self.ui.aut_btn_toggle_password.setText(hide_text if is_showing else show_text)


    #! Авторизация (вход в систему)
    def authorization(self):
        # Получаем введённые имя и пароль
        name = self.ui.aut_le_name.text()
        password = self.ui.aut_le_password.text()
        # Проверка данных для входа в систему
        self.check_input_authorization(str(name), str(password))

    #! Регистрация (создание аккаунта)
    def registration(self):
        # Получаем введённые имя и пароль
        name = self.ui.reg_le_name.text()
        password = self.ui.reg_le_password.text()
        # Проверка данных для создания аккаунта
        self.check_input_registration(str(name), str(password))


    #! Переход на экран авторизации
    def open_authorization(self, name, password):
        # Переключаемся на экран авторизации и устанавливаем заголовок
        self.ui.mid_swget.setCurrentIndex(0)
        self.ui.top_lb_title.setText("Authorization" if self.language == "English" else "Авторизация")
        # Очищаем поля ввода
        self.clear()
        # Заполняем поля переданными значениями
        self.ui.aut_le_name.setText(name)
        self.ui.aut_le_password.setText(password)

    #! Переход на экран регистрации
    def open_registration(self):
        # Переключаемся на экран регистрации и устанавливаем заголовок
        self.ui.mid_swget.setCurrentIndex(1)
        self.ui.top_lb_title.setText("Registration" if self.language == "English" else "Регистрация")
        # Очищаем поля ввода
        self.clear()


    #! Справка по требованиям к имени учетной записи
    def open_reference_name(self):
        # Словарь с переводами для требований к имени учетной записи
        references = {
            "English": {
                "title": "Account name requirements",
                "message": (
                    "The name of the login may contain the following elements:\n\n"
                    "> Latin letters\n"
                    "> Numbers range from 0 to 9\n"
                    "> Length from 5 to 25 characters"
                )
            },
            "Russian": {
                "title": "Требования к имени учетной записи",
                "message": (
                    "Имя учётной записи может содержать следующие элементы:\n\n"
                    "> Латинские буквы\n"
                    "> Числа, в диапазоне, от 0 до 9\n"
                    "> Длина от 5 до 25 символов"
                )
            }
        }
        # Подключение нужной справки в зависимости от выбранного языка (по умолчанию английский)
        ref = references.get(self.language, references["English"])
        # Подключение информационного окна с заголовком и текстом сообщения
        QtWidgets.QMessageBox.information(self, ref["title"], ref["message"])

    #! Справка по требованиям к паролю учетной записи
    def open_reference_password(self):
        # Словарь с переводами для требований к паролю учетной записи
        references = {
            "English": {
                "title": "Account password requirements",
                "message": (
                    "The password may contain the following elements:\n\n"
                    "> Latin letters\n"
                    "> Numbers range from 0 to 9\n"
                    "> Length from 5 to 25 characters\n"
                    "> Special characters (!, ?, @, #, $, %, +, -, _)"
                )
            },
            "Russian": {
                "title": "Требования к паролю учетной записи",
                "message": (
                    "Пароль учётной записи может содержать следующие элементы:\n\n"
                    "> Латинские буквы\n"
                    "> Числа, в диапазоне, от 0 до 9\n"
                    "> Длина от 5 до 25 символов\n"
                    "> Специальные символы (!, ?, @, #, $, %, +, -, _)"
                )
            }
        }
        # Подключение нужной справки в зависимости от выбранного языка (по умолчанию английский)
        ref = references.get(self.language, references["English"])
        # Подключение информационного окна с заголовком и текстом сообщения
        QtWidgets.QMessageBox.information(self, ref["title"], ref["message"])


    #! Очистка полей ввода (имя и пароль)
    def clear(self):
        # Очистка текстовых полей для имени и пароля
        for le in self.le_name + self.le_pass:
            le.clear()
        # Если кнопка отображает режим "Скрыть пароль", переключаем режим отображения
        if self.ui.aut_btn_toggle_password.text() in ["Hide password", "Скрыть пароль"]:
            self.toggle_password()


    #! Смена языка интерфейса
    def change_language(self):
        # Переключаем язык между английским и русским
        self.language = "Russian" if self.language == "English" else "English"

        # Словарь перевода всех текстов интерфейса
        translations = {
            "English": {
                "lang_button": "Russian",
                "system_name": "Automated system «TestСase»",
                "auth_title": "Authorization",
                "reg_title": "Registration",
                "aut_name": "Enter the account name",
                "aut_name_ph": "Name",
                "aut_pass": "Enter the account name",
                "aut_pass_ph": "Password",
                "log_in": "Log in",
                "create_acct": "Create an account",
                "toggle_show": "Show password",
                "toggle_hide": "Hide password",
                "reg_name": "Enter the account name",
                "reg_name_ph": "Name",
                "reg_pass": "Enter the account name",
                "reg_pass_ph": "Password",
                "reg_have": "I have an account",
            },
            "Russian": {
                "lang_button": "Английский",
                "system_name": "Автоматизированная система «Тест-Кейс»",
                "auth_title": "Авторизация",
                "reg_title": "Регистрация",
                "aut_name": "Введите имя учётной записи",
                "aut_name_ph": "Имя",
                "aut_pass": "Введите пароль учётной записи",
                "aut_pass_ph": "Пароль",
                "log_in": "Войти",
                "create_acct": "Создать учётную запись",
                "toggle_show": "Показать пароль",
                "toggle_hide": "Скрыть пароль",
                "reg_name": "Введите имя учётной записи",
                "reg_name_ph": "Имя",
                "reg_pass": "Введите пароль учётной записи",
                "reg_pass_ph": "Пароль",
                "reg_have": "Уже есть учётная запись",
            }
        }

        # Получаем переводы текущего языка
        t = translations[self.language]

        # Устанавливаем заголовок окна и переключатель языка
        self.setWindowTitle(t["system_name"])
        self.ui.top_btn_lang.setText(t["lang_button"])
        self.ui.top_lb_name.setText(t["system_name"])

        # Обновляем заголовок в зависимости от текущего режима (авторизация/регистрация)
        self.ui.top_lb_title.setText(t["auth_title"] if self.ui.mid_swget.currentIndex() == 0 else t["reg_title"])

        # Обновление текстов полей авторизации
        self.ui.aut_lb_name.setText(t["aut_name"])
        self.ui.aut_le_name.setPlaceholderText(t["aut_name_ph"])
        self.ui.aut_lb_password.setText(t["aut_pass"])
        self.ui.aut_le_password.setPlaceholderText(t["aut_pass_ph"])
        self.ui.aut_btn_logIn.setText(t["log_in"])
        self.ui.aut_btn_createAcct.setText(t["create_acct"])

        # Обновление текста на кнопке "Показать/Скрыть пароль"
        current_toggle = self.ui.aut_btn_toggle_password.text()
        if current_toggle in [t["toggle_show"], t["toggle_hide"]]:
            self.ui.aut_btn_toggle_password.setText(
                t["toggle_hide"] if current_toggle == t["toggle_show"] else t["toggle_show"]
            )
        else:
            self.ui.aut_btn_toggle_password.setText(t["toggle_show"])

        # Обновление текстов полей регистрации
        self.ui.reg_lb_name.setText(t["reg_name"])
        self.ui.reg_le_name.setPlaceholderText(t["reg_name_ph"])
        self.ui.reg_lb_password.setText(t["reg_pass"])
        self.ui.reg_le_password.setPlaceholderText(t["reg_pass_ph"])
        self.ui.reg_btn_createAcct.setText(t["create_acct"])
        self.ui.reg_btn_haveAcct.setText(t["reg_have"])


    #! Проверка данных при авторизации
    def check_input_authorization(self, name, password):
        # Проверка на пустые поля
        if not name or not password:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Authorization", "Name and/or password are not specified")
            else:
                QtWidgets.QMessageBox.information(self, "Авторизация", "Имя и/или пароль не указаны") 
            return

        # Получаем список всех аккаунтов из базы данных
        accounts = self.get_accounts()

        # Ищем аккаунт с совпадающим именем и длиной не менее 5 символов
        account_from_db = next(
            ((row[0], row[1], row[2], row[3]) for row in accounts if name == row[1] and len(name) >= 5),
            (None, None, None)
        )

        # Проверка имени и пароля
        if name == account_from_db[1] and password == account_from_db[2]:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Authorization", "Successful login to the account «TestCase»")
            else:
                QtWidgets.QMessageBox.information(self, "Авторизация", "Успешный вход в учётную запись «Тест-Кейс»")
            self.open_TCMain(account_from_db, self.language)
        else:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Authorization", "Incorrect name and/or password")
            else:
                QtWidgets.QMessageBox.information(self, "Авторизация", "Неверное имя и/или пароль")

    #! Проверка данных при регистрации
    def check_input_registration(self, name, password):
        # Получаем список всех аккаунтов из базы данных
        accounts = self.get_accounts()
        accounts_only_name = [row[1] for row in accounts]

        # Проверка на пустые поля
        if not name or not password:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Registration", "Name and/or password are not specified")
            else:
                QtWidgets.QMessageBox.information(self, "Регистрация", "Имя и/или пароль не указаны")        

        # Проверка длины имени и пароля
        elif len(name) < 5 or len(password) < 5:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Registration", "The name and password must contain at least 5 characters")
            else:
                QtWidgets.QMessageBox.information(self, "Регистрация", "Имя и пароль должны содержать минимум 5 символов")
                
        # Проверка уникальности имени
        elif name in accounts_only_name:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Registration", "This name is already in use")
            else:
                QtWidgets.QMessageBox.information(self, "Регистрация", "Данное имя уже используется")
                
        # Успешная регистрация
        else:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Registration", "Account creation was successful")
            else:
                QtWidgets.QMessageBox.information(self, "Регистрация", "Успешное создание учётной записи")              
            self.open_authorization(name, password)
            self.add_account(name, password, 0)
        

    #! Получение списка всех аккаунтов из базы данных
    def get_accounts(self):
        try:
            # Подключение к базе данных
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            # Выполнение запроса на выбор всех аккаунтов
            cursor.execute("SELECT acct_id, acct_name, acct_password, acct_admin FROM accounts")
            rows = cursor.fetchall()

            # Преобразование каждой строки в список строк и добавление в список аккаунтов
            accounts = [[str(row[0]), str(row[1]), str(row[2]), str(row[3])] for row in rows]

            # Закрытие соединения с базой данных
            conn.close()

            # Возврат данных в виде кортежа
            return tuple(accounts)

        except Exception as e:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Error", f"Error when receiving account data. Contact your system administrator\n\nError:\n{e}")
            else:
                QtWidgets.QMessageBox.information(self, "Ошибка", f"Ошибка при получении данных учётных записей. Обратитесь к своему системному администратору\n\nОшибка:\n{e}")                 


    #! Добавление нового аккаунта в базу данных
    def add_account(self, name, password, admin=False):
        try:
            # Подключение к базе данных
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            # SQL-запрос на добавление новой записи
            query = "INSERT INTO accounts (acct_name, acct_password, acct_admin) VALUES (?, ?, ?)"
            cursor.execute(query, (name, password, int(admin)))

            # Сохранение изменений и закрытие соединения
            conn.commit()
            conn.close()

        except Exception as e:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Error", f"Error when creating a new account. Contact your system administrator\n\nError:\n{e}")
            else:
                QtWidgets.QMessageBox.information(self, "Ошибка", f"Ошибка при создание новой учётной записи. Обратитесь к своему системному администратору\n\nОшибка:\n{e}")                 


    #! Открытие главного окна системы и передача данных учётной записи
    def open_TCMain(self, account_data, language):
        # Подключение модуля главного окна
        try:
            from tc_main import TCMain

            # Создание и отображение окна
            self.TCMain_window = TCMain(account_data, language)
            self.TCMain_window.show()

            # Закрытие текущего окна
            self.close()

        except Exception as e:
            if self.language == "English":
                QtWidgets.QMessageBox.information(self, "Error", f"Error opening the main application window. Contact your system administrator\n\nError:\n{e}")
            else:
                QtWidgets.QMessageBox.information(self, "Ошибка", f"Ошибка при открытии главного окна приложения. Обратитесь к своему системному администратору\n\nОшибка:\n{e}")                 

            
#! Запуск приложения   
if __name__ == "__main__":
    app = QtWidgets.QApplication([]) # Создание экземпляра приложения Qt
    application = TCAuth() # Создание основного окна приложения
    application.show()     # Отображение окна
    sys.exit(app.exec())   # Запуск главного цикла приложения и выход из программы при завершении
