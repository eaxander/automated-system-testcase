#! Подключение модулей, библиотек и сторонних файлов
from PyQt5 import QtCore, QtGui, QtWidgets #! Для создания пользовательского интерфейса
from ui.tc_interface import Ui_TCMain      #! Подключение интерфейса
from database import tc_database as db_run #! Подключение базы данных

import sys, os, shutil #! Для взаимодействия с системой
import docx            #! Для взаимодействия с файлами Microsoft Word
import datetime        #! Для взаимодействия с датами и временем
import webbrowser, re, ast

from modules.menu_actions  import toggle_menu  as _toggle_menu  #! Переключение меню
from modules.body_actions  import toggle_body  as _toggle_body  #! Переключение основной области
from modules.aside_actions import toggle_aside as _toggle_aside #! Переключение дополнительных областей
from modules.aside_actions import close_aside  as _close_aside  #! Закрыетие дополнительных областей
from languages.tc_language  import change_language  as _change_language
from themes.tc_theme        import change_theme     as _change_theme

    
#! Основной класс приложения
class TCMain(QtWidgets.QMainWindow):
    def __init__(self, acct_data, lang):
        #! Инициализация интерфейса
        super(TCMain, self).__init__()
        self.ui = Ui_TCMain()
        self.ui.setupUi(self)
        
        #! Инициализация местоположения в базе данных и настройка параметров аккаунта, языка и темы
        self.db_path   = r"database\tc_database.db"
        self.acct_data = acct_data
        self.language, self.theme = lang, "Light"
        self.initial_setup() # Первоначальная настройка приложения

    #! Первоначальная настройка приложения
    def initial_setup(self):
        self._setup_variables()   # Установка основных переменных
        self._setup_ui_elements() # Установка UI-элементов
        self._setup_validators()  # Установка валидаторов
        self._connect_signals()   # Подключение сигналов

    #! Первоначальная установка основных переменных
    def _setup_variables(self):
        self.acct_id    = int(self.acct_data[0]) # ID учётной записи
        self.acct_name  = str(self.acct_data[1]) # Имя учётной записи
        self.acct_admin = int(self.acct_data[3]) # Статус администратора (0, 1)

        # Инициализация переменных и получение UI-элементов для избранных тестовых групп и администраторов
        self.btn_admin    = [self.ui.btn_hdr_apanel, self.ui.btn_gr_cp_fave]
        self.btn_fave     = [self.ui.btn_gr_cp_fave, self.ui.btn_gr_cp_add,  self.ui.btn_gr_cp_edit, self.ui.btn_gr_cp_delete]
        self.btn_tc_fave  = [self.ui.btn_tc_cp_add,  self.ui.btn_tc_cp_edit, self.ui.btn_tc_cp_delete]

        self.group_select    = "Not selected" # Выбранная (текущая) тестовая группа
        self.testcase_select = "Not selected" # Выбранный (текущий) тест-кейс
        self.image_select    = "Not selected" # Путь к изображению для выбранного тест-кейса
        
        self.groups_layout    = self.ui.verticalLayout_56 # Область для добавления UI-элементов тестовых групп
        self.testcases_layout = self.ui.verticalLayout_64 # Область для добавления UI-элементов тест-кейсов

        # Инициализация переменных и получение тестовых группы, избранных тестовых групп и тест-кейсов
        self.groups      = list(enumerate(db_run.get_groups(self.db_path, self.acct_id), start = 1))
        self.groups_fave = list(enumerate(db_run.get_groups(self.db_path),               start = 1))
        self.testcases   = []

    #! Первоначальная установка UI-элементов
    def _setup_ui_elements(self):
        # Установление размеров приложения
        self.resize(900, 650)
        self.setMinimumSize(900, 650)
        screen_geometry = QtWidgets.QDesktopWidget().availableGeometry()
        self.move((screen_geometry.width() - self.width()) // 2, (screen_geometry.height() - self.height()) // 2)

        # Установление фиксированной ширины главного меню и скрытие дополнительных областей
        self.ui.area_menu.setFixedWidth(93)
        self.ui.area_aside1.hide()
        self.ui.area_aside2.hide()
        self.ui.pte_al_output.setReadOnly(True)
        
        # Отображение/скрытие UI-элементов для администраторов
        for btn in self.btn_admin:
            btn.setVisible(bool(self.acct_admin))

        # Открытие основной страницы
        self.toggle_body(0, ("Home", "Главная"))
        self.ui.cbox_as2_stg_theme.setChecked(True)
        self.ui.cbox_as1_tc_status.setCurrentIndex(0)

        # Установление максимального размера для вводимых полей
        self.ui.lb_as1_gr_name.setMaxLength(50)
        for ui_le in [self.ui.le_as1_ap_name, self.ui.le_as1_prf_name, self.ui.le_as1_prf_pass]:
            ui_le.setMaxLength(25)     

        # Смена языка и темы приложения
        self.change_language ("English" if self.language == "English" else "Russian")
        self.change_theme    ("Light"   if self.theme    == "Light"   else "Dark")

    #! Первоначальная установка валидаторов    
    def _setup_validators(self):
        # Создание валидаторов для вводимых полей
        group_validator    = QtGui.QRegExpValidator(QtCore.QRegExp(r"[0-9A-Za-zА-Яа-я ]+"))
        name_validator     = QtGui.QRegExpValidator(QtCore.QRegExp(r"[0-9A-Za-z]+"))
        password_validator = QtGui.QRegExpValidator(QtCore.QRegExp(r"[0-9A-Za-z!?@#$%+-_]+"))
        # Установление валидаторов для вводимых полей
        self.ui.lb_as1_gr_name.setValidator(group_validator)
        self.ui.le_as1_ap_name.setValidator(name_validator)
        self.ui.le_as1_prf_name.setValidator(name_validator)
        self.ui.le_as1_prf_pass.setValidator(password_validator)

    #! Первоначальная установка UI-элементов
    def _connect_signals(self):
        # Кнопки главного меню
        self.ui.btn_mn_menu.clicked.connect  (self.toggle_menu)
        self.ui.btn_mn_home.clicked.connect  (lambda: self.toggle_body(0, ("Home",       "Главная")))
        self.ui.btn_mn_algo.clicked.connect  (lambda: self.toggle_body(3, ("Algorithms", "Алгоритмы")))        
        self.ui.btn_mn_group.clicked.connect (lambda: self.open_body_page ("All"))
        self.ui.btn_mn_fave.clicked.connect  (lambda: self.open_body_page ("Fave"))

        # Закрытие дополнительных областей
        self.ui.btn_as1_close.clicked.connect (lambda: self.close_aside(1))
        self.ui.btn_as2_close.clicked.connect (lambda: self.close_aside(2))

        # Кнопки шапки
        self.ui.btn_hdr_apanel.clicked.connect   (lambda: self.toggle_aside(2, 0, ("Admin panel", "Панель администрирования"), "trello"))
        self.ui.btn_hdr_profile.clicked.connect  (lambda: self.toggle_aside(2, 1, ("Profile",     "Профиль"),                  "user"))
        self.ui.btn_hdr_ref.clicked.connect      (lambda: self.toggle_aside(2, 2, ("Reference",   "Справка"),                  "info"))
        self.ui.btn_hdr_settigns.clicked.connect (lambda: self.toggle_aside(2, 3, ("Settings",    "Настройки"),                "settings"))

        # Кнопки панели управления для тестовых групп
        self.ui.btn_gr_cp_fave.clicked.connect   (lambda: self.handle_group_action(("Favorite", "Избранная")))
        self.ui.btn_gr_cp_open.clicked.connect   (lambda: self.handle_group_action(("Open",     "Открыть")))
        self.ui.btn_gr_cp_save.clicked.connect   (lambda: self.handle_group_action(("Save",     "Сохранить")))
        self.ui.btn_gr_cp_add.clicked.connect    (lambda: self.handle_group_action(("Add",      "Добавить")))
        self.ui.btn_gr_cp_edit.clicked.connect   (lambda: self.handle_group_action(("Edit",     "Изменить")))
        self.ui.btn_gr_cp_delete.clicked.connect (lambda: self.handle_group_action(("Delete",   "Удалить")))

        # Кнопки панели управления для тест-кейса
        self.ui.btn_tc_cp_open.clicked.connect   (lambda: self.handle_testcase_action(("Open",   "Открыть")))
        self.ui.btn_tc_cp_add.clicked.connect    (lambda: self.handle_testcase_action(("Add",    "Добавить")))
        self.ui.btn_tc_cp_edit.clicked.connect   (lambda: self.handle_testcase_action(("Edit",   "Изменить")))
        self.ui.btn_tc_cp_delete.clicked.connect (lambda: self.handle_testcase_action(("Delete", "Удалить")))
        
        self.ui.btn_as2_vtc_actRes_image.clicked.connect (lambda: self.handle_image_action("Open"))
        self.ui.btn_as1_tc_actRes_image.clicked.connect  (lambda: self.handle_image_action("Add"))
        self.ui.btn_as1_tc_actRes_close.clicked.connect  (lambda: self.handle_image_action("Close"))
        
        # Кнопки для сохранения или отмены изменений первой дополнительной группы
        self.ui.btn_as1_apply.clicked.connect  (self.accept_changes)
        self.ui.btn_as1_cancel.clicked.connect (self.cancel_changes)

        # Админка
        self.ui.btn_as2_ap_appAdmin.clicked.connect      (lambda: self.setup_admin("Appoint"))
        self.ui.btn_as2_ap_createAccount.clicked.connect (lambda: self.setup_admin("Create"))
        self.ui.btn_as2_ap_rmFaveGroups.clicked.connect  (lambda: self.setup_admin("Remove"))

        self.ui.btn_as2_prf_changePass.clicked.connect (lambda: self.setup_user("Change"))
        self.ui.btn_as2_prf_logOut.clicked.connect     (lambda: self.setup_user("Log out"))

        self.ui.btn_as2_ref_manual.clicked.connect  (lambda: self.open_reference("User Manual", "All"))
        self.ui.btn_as2_ref_program.clicked.connect (lambda: self.open_reference("About Program"))
        self.ui.btn_as2_ref_author.clicked.connect  (lambda: self.open_reference("About Author"))

        self.ui.btn_cm_manual.clicked.connect  (lambda: self.open_reference("User Manual"))
        self.ui.btn_ref_manual.clicked.connect (lambda: self.open_reference("User Manual", "All"))

        self.ui.btn_as2_stg_lang_rus.clicked.connect (lambda: self.change_language("Russian"))
        self.ui.btn_as2_stg_lang_eng.clicked.connect (lambda: self.change_language("English"))

        self.ui.cbox_as2_stg_theme.clicked.connect(self.change_theme)

        self.ui.btn_al_analyze.clicked.connect (lambda: self.handle_algorithm_action("Analyze"))
        self.ui.btn_al_clear.clicked.connect   (lambda: self.handle_algorithm_action("Clear"))
        self.ui.btn_al_save.clicked.connect    (lambda: self.handle_algorithm_action("Save"))
        self.ui.btn_al_history.clicked.connect (lambda: self.handle_algorithm_action("Open"))

    #! Переключение главного меню
    def toggle_menu(self):
        try:
            _toggle_menu(self)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred in the main menu of the application. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка в главном меню приложения. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    #! Переключение страниц основной области
    def toggle_body(self, page_index, page_name):
        try:
            _toggle_body(self, page_index, page_name)
            self.ui.pte_al_input.clear()
            self.ui.pte_al_output.clear()
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred in the main application area. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка в основной области приложения. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)

    #! Переключение страниц дополнительной области
    def toggle_aside(self, aside_index, page_index, page_name, page_icon):
        try:
            _toggle_aside(self, aside_index, page_index, page_name, page_icon)
            if page_name[0] == "Profile":
                self.ui.lb_as2_prf_name.setText(str(self.acct_name))
                self.ui.lb_as2_prf_ID.setText(str(self.acct_id))
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred in the additional application area. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка в дополнительной области приложения. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    #! Закрытие дополнительных областей
    def close_aside(self, aside_index):
        try:
            _close_aside(self, aside_index)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when closing an additional application area. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при закрытии дополнительной области приложения. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    #! Переключение языка приложения
    def change_language(self, language):
        try:
            if language != self.language:
                self.language = language
                if self.ui.swget_aside1.isVisible():
                    _close_aside(self, 1)
                _close_aside(self, 2)
                self.toggle_body(0, ("Home", "Главная"))
            _change_language(self, language)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when switching the application language. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при переключении языка приложения. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    #! Переключение темы приложения
    def change_theme(self, theme):
        try:
            status = self.ui.cbox_as2_stg_theme.isChecked()

            light_config = _change_theme.light
            dark_config  = _change_theme.dark
            
            if status:
                self.setStyleSheet(light_config)
                color = "dark"
                self.theme = "Light"
            else:
                self.setStyleSheet(dark_config)
                color = "gray"
                self.theme = "Dark"

            icon_mappings = {
                self.ui.lb_hm_s1_icon: "search",
                self.ui.lb_hm_s2_icon: "search",
                self.ui.lb_gr_cp_icon: "trello",
                self.ui.lb_tc_cp_icon: "trello",
                self.ui.lb_as2_stg_lang_icon: "globe",
                self.ui.lb_as2_stg_theme_icon: "layout",
                self.ui.lb_as2_icon: "settings",
            }

            for widget, icon_name in icon_mappings.items():
                widget.setPixmap(QtGui.QPixmap(f":/{color}/icons 24px/{color}/{color} {icon_name}.svg"))

            aside1_icons = {
                0: "folder",
                1: "clipboard",
                2: "trello",
                3: "settings",
                4: "user",
            }
            
            aside1_index = self.ui.swget_aside1.currentIndex()
            if aside1_index in aside1_icons:
                aside1_icon = f":/{color}/icons 24px/{color}/{color} {aside1_icons[aside1_index]}.svg"
                self.ui.lb_as1_icon.setPixmap(QtGui.QPixmap(aside1_icon))

            page_title = self.ui.lb_hdr_title.text()
            if page_title in ["Home", "Главная", "Algorithms", "Алгоритмы"]:
                pass
            elif page_title in ["Test groups", "Тестовые группы", "Favourites", "Избранное"]:
                self.display_elements("All")
            else:
                self.display_elements("Testcases", "Add")
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when switching the application theme. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при переключении темы приложения. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    def open_reference(self, cmd, type_ = None):
        if cmd == "About Program":
            title = f"About the program" if self.language == "English" else f"О программе"
            text  = f"The automated Test Case system is a convenient program for creating, storing and editing tests designed to verify the operation of programs and applications. It allows you to group tests, mark important scenarios, save results to a document, and easily manage the entire testing structure.\n\nThe program supports account registration and login, and provides different access levels for users and administrators. Built-in functions for customizing the appearance, changing the language, as well as reference materials.\n\nAll data is stored on the user's computer, without the need for an Internet connection, which ensures security and ease of use.\n\nThe automated Test Case system is suitable for both beginners and experienced professionals whoneed to organize the testing process simply and efficiently.\n\n© Dmitriev Corporation, 2025" if self.language == "English" else f"Автоматизированная система «Тест-Кейс» - это удобная программа для создания, хранения и редактирования тестов, предназначенных для проверки работы программ и приложений. С её помощью можно объединять тесты в группы, отмечать важные сценарии, сохранять результаты в документ и легко управлять всей структурой тестирования.\n\nПрограмма поддерживает регистрацию и вход в аккаунт, а также предоставляет разные уровни доступа для пользователей и администраторов. Встроены функции настройки внешнего вида, смены языка, а также справочные материалы.\n\nВсе данные хранятся на компьютере пользователя, без необходимости подключения к Интернету, что обеспечивает безопасность и удобство использования.\n\nАвтоматизированная система «Тест-Кейс» подойдёт как для начинающих, так и для опытных специалистов,которым важно организовать процесс тестирования просто и эффективно\n\n© Dmitriev Corporation, 2025"
            QtWidgets.QMessageBox.information(self, title, text)
        elif cmd == "About Author":
            title = f"About the author" if self.language == "English" else f"Об авторе"
            text  = f"Thesis «Automated system «TestCase»\n\nCompleted by a cadet of 431 academic groups of the 4th full–time course of TATK GA - a branch of MGTU GA\nSpecialty: 09.02.07 «Information systems and programming»\nDmitriev Alexander Sergeevich\n\nContacts:\nrench3@ya.ru\n\n© Dmitriev Corporation, 2025" if self.language == "English" else f"Дипломная работа «Автоматизированная система «Тест-кейс»\n\nВыполнил курсант 431 учебной группы 4 курса очной формы обучения ТАТК ГА – филиал МГТУ ГА\nСпециальность: 09.02.07 «Информационные системы и программирование»\nДмитриев Александр Сергеевич\n\nКонтакты:\nrench3@ya.ru\n\n© Dmitriev Corporation, 2025"
            QtWidgets.QMessageBox.information(self, title, text)
        elif cmd == "User Manual":
            try:
                if self.language == "English":
                    webbrowser.open(r"resources\user manual en.pdf", new = 2)
                else:
                    webbrowser.open(r"resources\user manual ru.pdf", new = 2)
            except Exception as e:
                if self.language == "English":
                    title = "Error"
                    text =  f"An error occurred when opening the instruction manual. Contact your system administrator\n\nError:\n{e}"
                else:
                    title = "Ошибка"
                    text = f"При открытии руководства по эксплуатации произошла ошибка. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
                QtWidgets.QMessageBox.information(self, title, text)
        
    def setup_user(self, cmd, names = None, icon = None):
        if cmd == "Change":
            self.toggle_aside(1, 3, ("Change the password", "Изменить пароль"), "user-plus")
            self.ui.le_as1_prf_name.setText(self.acct_name)
            self.ui.le_as1_prf_name.setEnabled(False)
            self.ui.lb_as1_prf_title.hide()
        elif cmd == "Log out":
            try:
                from tc_auth import TCAuth
                self.TCAuth_window = TCAuth()
                self.TCAuth_window.show()
                self.close()
            except Exception as e:
                title = "Error" if self.language == "English" else "Ошибка"
                text = f"Error opening the auntefication application window. Contact your system administrator\n\nError:\n{e}" if self.language == "English" else f"Ошибка при открытии главного окна аунтефикации. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
                QtWidgets.QMessageBox.information(self, title, text)                

        
    def setup_admin(self, cmd, names = None, icon = None):
        if cmd == "Appoint":
            _toggle_aside(self, 1, 2, ("Appoint a new administrator", "Назначить нового администратора"), "user-check")
        elif cmd == "Create":
            _toggle_aside(self, 1, 3, ("Creating a new account", "Создать новый аккаунт"), "user-plus")
            self.ui.lb_as1_prf_title.show()
        elif cmd == "Remove":            
            is_english = self.language == "English"
            title = "Favourites test groups" if is_english else "Избранные тестовые группы"
            text = (f"Do you really want to remove all the favourites test groups?" if is_english else f"Вы действительно хотите убрать все избранные тестовые группы?")
            reply = QtWidgets.QMessageBox.question(self, title, text, QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No, QtWidgets.QMessageBox.No)
            if reply == QtWidgets.QMessageBox.Yes:
                for gr in self.groups_fave:
                    group_id, group_name = gr[1][0], gr[1][2]
                    db_run.uset_groups_fave(self.db_path, group_id, group_name)
                self._setup_variables()
                self.display_elements("All" if self.ui.lb_gr_title.text() in ["TEST GROUPS", "ТЕСТОВЫЕ ГРУППЫ"] else "Fave")
                text = (f"All selected test groups have been successfully removed" if is_english else f"Все выбранные тестовые группы были успешно убраны")
                QtWidgets.QMessageBox.information(self, title, text)
                
    #! Открытие основной области: тестовые группы или избранное
    def open_body_page(self, group_type):
        try:
            page_config = {"All": ("Test groups", "Тестовые группы"), "Fave": ("Favourites", "Избранное"), "Testcases": ("Test case", "Тест-кейс"),}
            titles = page_config.get(group_type)
            title = self.ui.lb_gr_title.text()
            if (title not in [title.upper() for title in titles]) and (self.group_select != "Not selected"):
                self.on_group_clicked(*self.group_select)
            self.toggle_body(1, titles)
            self.display_elements(group_type)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when opening the main area. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при открытии главной области. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
            
    #! Отображение UI-элементов тестовых групп, избранных тестовых групп или тест-кейсов
    def display_elements(self, ui_type, operation = None):
        try:
            count_all       = len(self.groups)
            count_fave      = len(self.groups_fave)
            count_testcases = len(self.testcases)
            def show_or_hide_label(count, label):
                if count != 0:
                    label.hide()
                    return True
                else:
                    label.show()
                    return False
            if ui_type in ["All", "Fave"]:
                self.clear_layout(self.groups_layout)
                groups = self.groups if ui_type == "All" else self.groups_fave
                if show_or_hide_label(len(groups), self.ui.lb_group_info):
                    for group in groups:
                        self.ui_group_add(group[0], group[1][1], group[1][0], group[1][2], group[1][3], group[1][4])
            elif ui_type == "Testcases":
                self.clear_layout(self.testcases_layout)
                group_name = self.ui.lb_tc_name.text()
                group_id = db_run.get_group_id(self.db_path, self.acct_id, group_name)[0][0]
                tc = list(enumerate(db_run.get_testcases(self.db_path, self.acct_id, group_id, group_name), start = 1))
                if show_or_hide_label(len(tc), self.ui.lb_testcase_info):
                    for testcase in tc:
                        self.ui_testcase_add(testcase[0], *testcase[1][:12])
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when displaying test groups or test cases. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при отображении тестовых групп или тест-кейсов. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    #! Очистка выбранной области от UI-элементов           
    def clear_layout(self, layout):
        try:
            for i in reversed(range(layout.count())):
                widget = layout.takeAt(i).widget()
                if widget:
                    widget.deleteLater()
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when clearing test groups or test cases. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при очистки тестовых групп или тест-кейсов. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)                    

    def handle_group_action(self, action):
        try:
            name_en, name_ru = action[0], action[1]

            # Если ничего не выбрано и операция не "Add"
            if self.group_select == "Not selected" and name_en != "Add":
                title = f"{name_en} test group" if self.language == "English" else f"{name_ru} тестовая группа"
                text  = "No test group selected" if self.language == "English" else "Тестовая группа не выбрана"
                QtWidgets.QMessageBox.information(self, title, text)
                self.group_operation = "Not selected"
                return
            # Операция: Редактирование
            if name_en == "Edit":
                self.group_operation = "Edit"
                if self.ui.swget_aside1.isVisible():
                    msg = ("Before changing another test group, close the current one" if self.language == "English" else "Прежде чем менять другую тестовую группу, закройте текущую")
                    title = "Edit test group" if self.language == "English" else "Изменить тестовую группу"
                    QtWidgets.QMessageBox.information(self, title, msg)
                else:
                    self.ui.lb_as1_gr_name.setText(self.group_select[3])
                    self.toggle_aside(1, 0, ("Edit test group", "Изменить тестовую группу"), "folder")
                return
            # Операция: Добавление
            if name_en == "Add":
                if len(self.groups) > 49:
                    msg = ("There can be no more than 50 test groups in total" if self.language == "English" else "Всего может быть не более 50 тестовых групп")
                    title = "Add test group" if self.language == "English" else "Добавить тестовую группу"
                    QtWidgets.QMessageBox.information(self, title, msg)
                else:
                    self.ui.lb_as1_gr_name.clear()
                    self.group_operation = "Add"
                    self.toggle_aside(1, 0, ("Add test group", "Добавить тестовую группу"), "folder-plus")
                return
            # Остальные операции
            acct_id, group_id, group_name, short_name, group_fave = (self.group_select[0], self.group_select[2], self.group_select[3], self.group_select[4], self.group_select[5],)
            if name_en == "Favorite":
                self.group_fave(acct_id, group_id, group_name, group_fave)
            elif name_en == "Open":
                self.group_open(acct_id, group_id, group_name)
            elif name_en == "Save":
                testcases = list(enumerate(db_run.get_testcases(self.db_path, self.acct_id, group_id, group_name), start = 1))
                if not testcases:
                    msg = ("The test group is empty" if self.language == "English" else "Тестовая группа пуста")
                    title = "Save test group" if self.language == "English" else "Сохранить тестовую группу"
                    QtWidgets.QMessageBox.information(self, title, msg)
                else:
                    self.group_save(acct_id, group_id, group_name, short_name)
            elif name_en == "Delete":
                self.group_delete(acct_id, group_id, group_name)
            # Обновление отображения
            self.on_group_clicked(*self.group_select)
            self._setup_variables()
            self.display_elements("All" if self.ui.lb_gr_title.text() in ["TEST GROUPS", "ТЕСТОВЫЕ ГРУППЫ"] else "Fave")
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred while working with the test groups. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при работе с тестовыми группами. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    def group_fave(self, acct_id, group_id, group_name, group_fave):
        is_english = self.language == "English"
        title = "Favourite test group" if is_english else "Избранная тестовая группа"
        text = (f"Assign the test group «{group_name} (ID: {group_id})» as a favorite?" if is_english else f"Назначить тестовую группу «{group_name} (ID: {group_id})» избранной?")
        reply = QtWidgets.QMessageBox.question(self, title, text, QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No, QtWidgets.QMessageBox.No)
        if reply == QtWidgets.QMessageBox.Yes:
            new_fave_status = 0 if group_fave else 1
            db_run.set_group_fave(self.db_path, acct_id, group_id, group_name, new_fave_status)
    def group_delete(self, acct_id, group_id, group_name):
        is_english = self.language == "English"
        title = "Delete test group" if is_english else "Удалить тестовую группу"
        text = (f"Delete the test group «{group_name} (ID: {group_id})»?" if is_english else f"Удалить тестовую группу «{group_name} (ID: {group_id})»?")
        reply = QtWidgets.QMessageBox.question(self, title, text, QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No, QtWidgets.QMessageBox.No)
        if reply == QtWidgets.QMessageBox.Yes:
            db_run.group_delete(self.db_path, acct_id, group_id, group_name)
    def group_open(self, acct_id, group_id, group_name):
        self.toggle_body(2, ("Test case", "Тест-кейс"))
        self.ui.lb_tc_name.setText(group_name)
        self.testcases = list(enumerate(db_run.get_testcases(self.db_path, acct_id, group_id, group_name), start = 1))
        self.display_elements("Testcases")
        for btn in self.btn_tc_fave:
            if self.ui.lb_gr_title.text() in ["FAVOURITES", "ИЗБРАННОЕ"]:
                btn.hide()
            else:
                btn.show()
            
    def group_save(self, acct_id, group_id, group_name, short_name):
        testcases = list(enumerate(db_run.get_testcases(self.db_path, acct_id, group_id, group_name), start=1))
        if not testcases:
            title = "Save test group" if self.language == "English" else "Сохранить тестовую группу"
            text = "The test group is empty" if self.language == "English" else "Тестовая группа пуста"
            QtWidgets.QMessageBox.information(self, title, text)
            return
        doc = docx.Document()
        section = doc.sections[0]
        section.top_margin = docx.shared.Cm(2)
        section.bottom_margin = docx.shared.Cm(2)
        section.left_margin = docx.shared.Cm(3)
        section.right_margin = docx.shared.Cm(1.5)
        pf = doc.styles["Normal"].paragraph_format
        pf.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.LEFT
        pf.left_indent = pf.right_indent = pf.first_line_indent = docx.shared.Cm(0)
        pf.mirror_indents = False
        pf.space_before = pf.space_after = docx.shared.Pt(0)
        pf.line_spacing = 1.5
        h1_text = "Automated system «TestCase»" if self.language == "English" else "Автоматизированная система «Тест-кейс»"
        h1 = doc.add_heading(f"{h1_text}, © Dmitriev Corporation, 2025", level=2)
        h1.runs[0].font.name = "Calibri"
        h1.runs[0].font.size = docx.shared.Pt(12)
        h2 = doc.add_heading(group_name.upper(), level=0)
        h2_run = h2.runs[0]
        h2_run.font.name = "Calibri"
        h2_run.font.size = docx.shared.Pt(16)
        h2_run.font.bold = True
        h2_run.font.color.rgb = docx.shared.RGBColor(79, 129, 189)
        self.add_testcase_tables(doc, short_name, testcases)
        desktop_path = QtCore.QStandardPaths.writableLocation(QtCore.QStandardPaths.DesktopLocation)
        default_filename = os.path.join(desktop_path, f"{acct_id}_{group_id}_{group_name}.docx")
        file_dialog_title = "Save test group as..." if self.language == "English" else "Сохранить тестовую группу как..."
        filepath, _ = QtWidgets.QFileDialog.getSaveFileName(self, file_dialog_title, default_filename, "Word Document (*.docx)")
        if not filepath:
            return
        if not filepath.endswith(".docx"):
            filepath += ".docx"
        doc.save(filepath)
        title = "Save test group" if self.language == "English" else "Сохранить тестовую группу"
        text = f"Successfully saved as:\n{filepath}" if self.language == "English" else f"Успешно сохранено как:\n{filepath}"
        QtWidgets.QMessageBox.information(self, title, text)
        os.startfile(filepath)
    def add_testcase_tables(self, doc, short_name, testcases):
        if self.language == "English":
            fields = ["ID", "Target", "Precondition", "Steps", "Expected result", "Actual result", "Status"]
            status_text = {0: "Successfully", 1: "Unsuccessfully"}
        else:
            fields = ["ID", "Цель", "Предусловие", "Шаги", "Ожидаемый результат", "Фактический результат", "Статус"]
            status_text = {0: "Успешно", 1: "Безуспешно"}
        field_indices = {"ID": 0, "Target": 5, "Цель": 5, "Precondition": 6, "Предусловие": 6, "Steps": 7, "Шаги": 7, "Expected result": 8, "Ожидаемый результат": 8, "Actual result": 9, "Фактический результат": 9, "Status": 10, "Статус": 10}
        for key, record in testcases:
            name = record[4]
            doc.add_paragraph()
            table = doc.add_table(rows=1, cols=2, style="Table Grid")
            hdr_cell = table.rows[0].cells[0].merge(table.rows[0].cells[1])
            hdr_paragraph = hdr_cell.paragraphs[0]
            hdr_paragraph.clear()
            hdr_run = hdr_paragraph.add_run(name)
            hdr_run.font.bold = True
            for fld in fields:
                cells = table.add_row().cells
                cells[0].text = fld
                if fld == "ID":
                    cells[1].text = str(key)
                elif fld in ["Actual result", "Фактический результат"] and record[11] != "Not selected":
                    image_path = record[11]
                    if os.path.isfile(image_path):
                        paragraph = cells[1].paragraphs[0]
                        run = paragraph.add_run()
                        try:
                            run.add_picture(image_path, width=docx.shared.Cm(12))
                        except Exception as e:
                            text = f"Error loading image: {e}" if self.language == "English" else f"Ошибка загрузки изображения: {e}"
                            cells[1].text = text
                    else:
                        text = f"Image not found: {image_path}" if self.language == "English" else f"Изображение не найдено: {image_path}"
                        cells[1].text = text
                elif fld in ["Status", "Статус"]:
                    status_value = record[field_indices[fld]]
                    cells[1].text = status_text.get(status_value, "Unknown")
                else:
                    value = record[field_indices[fld]]
                    cells[1].text = str(value) if value is not None else ""

    def analyze_complexity(self, code_text):
        if re.search(r"\bsorted\b|\.sort\(", code_text):
            text = f"Linearithmic complexity — O(n log n)\nA combination of linear and logarithmic growth. It is often found in sorting algorithms" if self.language == "English" else f"Линеарифметическая сложность — O(n log n)\nКомбинация линейного и логарифмического роста. Часто встречается в алгоритмах сортировки"        
            return text
        if re.search(r"\bmath\.log\b|log\(|binary_search", code_text, flags = re.IGNORECASE):
            text = f"Logarithmic complexity — O(log n)\nThe execution time increases logarithmically. For example, binary search" if self.language == "English" else f"Логарифмическая сложность — O(log n)\nВремя выполнения растет логарифмически. Например, двоичный поиск" 
            return text
        loops = re.findall(r"^\s*(for|while)\b", code_text, flags = re.MULTILINE)
        if loops:
            lines = code_text.splitlines()
            stack = []
            max_depth = 0
            for line in lines:
                indent = len(line) - len(line.lstrip())
                if re.match(r"\s*(for|while)\b", line):
                    stack.append(indent)
                    max_depth = max(max_depth, len(stack))
                while stack and indent <= stack[-1] and not re.match(r"\s*(for|while)\b", line):
                    stack.pop()
            if max_depth == 1:
                text = f"Linear complexity — O(n)\nThe execution time increases in proportion to the size of the input data. One level of the cycle" if self.language == "English" else f"Линейная сложность — O(n)\nВремя выполнения растет пропорционально размеру входных данных. Один уровень цикла"
                return text
            elif max_depth >= 2:
                text = f"Polynomial complexity — O(n^{max_depth})\nThe execution time increases proportionally n^{max_depth}\nThe depth of nested loops is {max_depth}" if self.language == "English" else f"Полиномиальная сложность — O(n^{max_depth})\nВремя выполнения растет пропорционально n^{max_depth}\nГлубина вложенных циклов равна {max_depth}"
                return text
        text = f"Constant complexity — O(1)\nThe algorithm performs a fixed number of operations regardless of the size of the input data" if self.language == "English" else f"Константная сложность — O(1)\nАлгоритм выполняет фиксированное число операций независимо от размера входных данных"
        return text
    
    def handle_algorithm_action(self, action):
        try:
            algo_input  = self.ui.pte_al_input.toPlainText()
            algo_output = self.ui.pte_al_output.toPlainText()
            
            if action == "Analyze":
                if not algo_input:
                    error_title = f"Error in algorithm analysis" if self.language == "English" else f"Ошибка в анализе алгоритма"
                    error_text  = f"It is necessary to introduce an analysis algorithm" if self.language == "English" else f"Необходимо ввести алгоритм анализа"
                    QtWidgets.QMessageBox.warning(self, error_title, error_text) 
                else:                    
                    try:
                        ast.parse(algo_input)
                    except SyntaxError as e:
                        error_title = f"Syntax error" if self.language == "English" else f"Ошибка синтаксиса"
                        error_text  = f"Incorrect Python code has been entered:\n{e}" if self.language == "English" else f"Введён некорректный Pythonкод:\n{e}"
                        QtWidgets.QMessageBox.warning(self, error_title, error_text)
                        error_text = f"Syntax error" if self.language == "English" else "Ошибка синтаксиса"
                        self.ui.pte_al_output.setPlainText(error_text)
                        return
            
                    complexity = self.analyze_complexity(algo_input)
                    self.ui.pte_al_output.setPlainText(complexity)

            elif action == "Clear":
                self.ui.pte_al_input.clear()
                self.ui.pte_al_output.clear()
                
            elif action == "Save":  
                if not algo_output and not algo_input:
                    error_title = f"Error saving Python file" if self.language == "English" else f"Ошибка при сохранение Python файла"
                    error_text  = f"Before saving the algorithm, it is necessary to perform a complexity analysis" if self.language == "English" else f"Перед сохранением алгоритма необходимо провести анализ сложности"
                    QtWidgets.QMessageBox.warning(self, error_title, error_text)
                else:
                    page_title = self.ui.lb_al_title.text()
                    doc = docx.Document()
                    section = doc.sections[0]
                    section.top_margin = docx.shared.Cm(2)
                    section.bottom_margin = docx.shared.Cm(2)
                    section.left_margin = docx.shared.Cm(3)
                    section.right_margin = docx.shared.Cm(1.5)
                    pf = doc.styles["Normal"].paragraph_format
                    pf.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.LEFT
                    pf.left_indent = pf.right_indent = pf.first_line_indent = docx.shared.Cm(0)
                    pf.mirror_indents = False
                    pf.space_before = pf.space_after = docx.shared.Pt(0)
                    pf.line_spacing = 1.5
                    h1_text = "Automated system «TestCase»" if self.language == "English" else "Автоматизированная система «Тест-кейс»"
                    h1 = doc.add_heading(f"{h1_text}, © Dmitriev Corporation, 2025", level=2)
                    h1.runs[0].font.name = "Calibri"
                    h1.runs[0].font.size = docx.shared.Pt(12)
                    h2 = doc.add_heading(page_title, level = 0)
                    h2_run = h2.runs[0]
                    h2_run.font.name = "Calibri"
                    h2_run.font.size = docx.shared.Pt(16)
                    h2_run.font.bold = True
                    h2_run.font.color.rgb = docx.shared.RGBColor(79, 129, 189)
                    doc.add_paragraph()
                    title_input = "Input" if self.language == "English" else "Ввод"
                    p_input_ = doc.add_paragraph()
                    p_input_.add_run(f"{title_input}:").bold = True
                    p_input  = doc.add_paragraph()
                    p_input.add_run(f"{algo_input}").italic = True
                    doc.add_paragraph()
                    title_output = "Output" if self.language == "English" else "Вывод"
                    p_output_ = doc.add_paragraph()
                    p_output_.add_run(f"{title_output}:").bold = True
                    p_output  = doc.add_paragraph(algo_output)
                    desktop_path = QtCore.QStandardPaths.writableLocation(QtCore.QStandardPaths.DesktopLocation)
                    default_filename = os.path.join(desktop_path, f"{self.acct_id}_{page_title}.docx")
                    file_dialog_title = "Save Algorithm analysis as..." if self.language == "English" else "Сохранить анализ алгоритма как..."
                    filepath, _ = QtWidgets.QFileDialog.getSaveFileName(self, file_dialog_title, default_filename, "Word Document (*.docx)")
                    if not filepath:
                        return
                    if not filepath.endswith(".docx"):
                        filepath += ".docx"
                    doc.save(filepath)
                    title = "Save Algorithm analysis" if self.language == "English" else "Сохранить анализ алгоритма"
                    text = f"Successfully saved as:\n{filepath}" if self.language == "English" else f"Успешно сохранено как:\n{filepath}"
                    QtWidgets.QMessageBox.information(self, title, text)
                    os.startfile(filepath)
                
            elif action == "Open":
                self.ui.pte_al_input.clear()
                self.ui.pte_al_output.clear()
                title = "Select the Python file" if self.language == "English" else "Выберите Python файл"
                desktop_path = QtCore.QStandardPaths.writableLocation(QtCore.QStandardPaths.DesktopLocation)
                path, _ = QtWidgets.QFileDialog.getOpenFileName(self, title, desktop_path, "Python Files (*.py)")
                if not path:
                    return
                try:
                    with open(path, "r", encoding = "utf-8") as f:
                        text = f.read()
                except Exception as e:
                    error_title = f"Error reading Python file" if self.language == "English" else f"Ошибка при чтение Python файла"
                    error_text  = f"Couldn't read Python file: {e}" if self.language == "English" else f"Не удалось прочитать Python файл: {e}"
                    QtWidgets.QMessageBox.warning(self, error_title, error_text)
                    return
                self.ui.pte_al_input.setPlainText(text)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred while working with the algorithms. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при работе с алгоритмами. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    #! Отменить изменения
    def cancel_changes(self):
        try:
            
            # Подтверждение отмены
            title = "Cancel changes" if self.language == "English" else "Отменить изменения"
            text  = "Are you sure you want to discard changes?" if self.language == "English" else "Вы уверены, что хотите отменить изменения?"
            reply = QtWidgets.QMessageBox.question(self, title, text, QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No, QtWidgets.QMessageBox.No)
            if reply != QtWidgets.QMessageBox.Yes:
                return
            # Сброс полей группы
            self.ui.le_as1_prf_name.setEnabled(True)
            self.ui.lb_as1_gr_name.clear()
            # Сброс полей тест-кейса
            self.ui.pte_as1_tc_target.clear()
            self.ui.pte_as1_tc_precondition.clear()
            self.ui.pte_as1_tc_steps.clear()
            self.ui.pte_as1_tc_expRes.clear()
            self.ui.pte_as1_tc_actRes.clear()
            self.ui.le_as1_ap_name.clear()
            self.ui.le_as1_prf_name.clear()
            self.ui.le_as1_prf_pass.clear()
            self.ui.cbox_as1_tc_status.setCurrentIndex(0)
            self.image_select = "Not selected"
            # Восстановление предыдущего выбора
            if self.group_select != "Not selected":
                self.on_group_clicked(*self.group_select)
            if self.testcase_select != "Not selected":
                self.on_testcase_clicked(*self.testcase_select)
            # Возврат UI в прежнее состояние
            self._setup_variables()
            page_title = self.ui.lb_hdr_title.text()
            if page_title in ["Home", "Главная", "Algorithms", "Алгоритмы"]:
                pass
            elif page_title in ["Test groups", "Тестовые группы", "Favourites", "Избранное"]:
                self.display_elements("All")
            else:
                self.display_elements("Testcases", "Add")
            self.close_aside(1)

        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred while canceling the changes. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при отмене изменений. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)                    
            
    #! Принять изменения
    def accept_changes(self):
        try:

            page_index = self.ui.swget_aside1.currentIndex()
            page_name = self.ui.lb_as1_title.text()
            group_none  = f"The name of the test group must not be empty" if self.language == "English" else f"Имя тестовой группы не должно быть пустым"
            group_min   = f"The name of the test group must not be less than 25 characters long" if self.language == "English" else f"Имя тестовой группы не должно быть меньше 25 символов"
            group_exist = f"The name of the test group is already occupied" if self.language == "English" else f"Имя тестовой группы уже занято"

            # Добавить тестовую группу
            if (page_index == 0) and (page_name in ["Add test group", "Добавить тестовую группу"]):
                group_name = self.ui.lb_as1_gr_name.text().strip()
                if len(group_name) == 0:
                    QtWidgets.QMessageBox.information(self, page_name, group_none)
                    return
                elif len(group_name) < 25:
                    QtWidgets.QMessageBox.information(self, page_name, group_min)
                    return
                elif group_name in [group[1][2] for group in self.groups]:
                    QtWidgets.QMessageBox.information(self, page_name, group_exist)
                    return
                else:
                    db_run.group_add(self.db_path, self.acct_id, group_name)
                    self.close_aside(1)

            # Изменить тестовую группу
            elif (page_index == 0) and (page_name in ["Edit test group", "Изменить тестовую группу"]):
                group_name = self.ui.lb_as1_gr_name.text().strip()
                if len(group_name) == 0:
                    QtWidgets.QMessageBox.information(self, page_name, group_none)
                    return
                elif len(group_name) < 25:
                    QtWidgets.QMessageBox.information(self, page_name, group_min)
                    return
                elif group_name in [group[1][2] for group in self.groups]:
                    QtWidgets.QMessageBox.information(self, page_name, group_exist)
                    return
                else:
                    db_run.group_edit(self.db_path, self.group_select[0], self.group_select[2], group_name)
                    self.close_aside(1)
                    
            # Добавить тест-кейс
            elif (page_index == 1) and (page_name in ["Add test case", "Добавить тест-кейс"]):
                text_edits = [self.ui.pte_as1_tc_target, self.ui.pte_as1_tc_precondition, self.ui.pte_as1_tc_steps, self.ui.pte_as1_tc_expRes, self.ui.pte_as1_tc_actRes]
                if any(not edit.toPlainText().strip() for edit in text_edits):
                    text = f"One of the text fields is not filled in" if self.language == "English" else f"Одно из текстовых полей не заполнено"
                    QtWidgets.QMessageBox.information(self, page_name, text)
                    return
                else:
                    status = self.ui.cbox_as1_tc_status.currentIndex()
                    group_name = self.ui.lb_tc_name.text()
                    group_id = db_run.get_group_id(self.db_path, self.acct_id, group_name)[0][0]
                    db_run.testcase_add(self.db_path, group_id, text_edits[0].toPlainText(), text_edits[1].toPlainText(), text_edits[2].toPlainText(), text_edits[3].toPlainText(), text_edits[4].toPlainText(), status)
                    if self.image_select != "Not selected":
                        testcase_id = db_run.get_testcase_id(self.db_path, group_id)[-1][0]
                        date = datetime.date.today().strftime("%Y-%m-%d")
                        image_name = f"database\image\{date}_{self.acct_id}-{group_id}-{testcase_id}.png"
                        shutil.copy(self.image_select, image_name)
                        db_run.testcase_update(self.db_path, group_id, testcase_id, image_name)
                    self.close_aside(1)
                    
            # Изменить тест-кейс            
            elif (page_index == 1) and (page_name in ["Edit test case", "Изменить тест-кейс"]):
                text_edits = [self.ui.pte_as1_tc_target, self.ui.pte_as1_tc_precondition, self.ui.pte_as1_tc_steps, self.ui.pte_as1_tc_expRes, self.ui.pte_as1_tc_actRes]                
                if any(not edit.toPlainText().strip() for edit in text_edits):
                    text = f"One of the text fields is not filled in" if self.language == "English" else f"Одно из текстовых полей не заполнено"
                    QtWidgets.QMessageBox.information(self, page_name, text)
                    return
                else:                
                    status = self.ui.cbox_as1_tc_status.currentIndex()
                    group_name = self.ui.lb_tc_name.text()
                    group_id = self.save_tc[2]
                    testcase_id = self.save_tc[3]
                    testcase = self.save_tc
                    current_image = self.ui.lb_as1_tc_actRes_title.text()
                    
                    if current_image == "Not selected":
                        self.image_name = "Not selected"
                        if  testcase[12] != "Not selected":
                            os.remove(testcase[12])
                    elif f"database\image\{current_image}" ==  testcase[11]:
                        self.image_name = f"database\image\{current_image}"
                    else:
                        date = datetime.date.today().strftime("%Y-%m-%d")
                        self.image_name = f"database\image\{date}_{self.acct_id}-{group_id}-{testcase_id}.png"
                        shutil.copy(self.image_select, self.image_name)
                    db_run.testcase_edit(self.db_path, group_id, testcase_id, text_edits[0].toPlainText(), text_edits[1].toPlainText(), text_edits[2].toPlainText(), text_edits[3].toPlainText(),  text_edits[4].toPlainText(), status, self.image_name)
                    self.close_aside(1)
                    
            # Назначить администратора        
            elif (page_index == 2) and (page_name in ["Appoint a new administrator", "Назначить нового администратора"]):
                accts      = db_run.get_accounts(self.db_path)
                accts_name = [row[1] for row in accts]
                
                name = self.ui.le_as1_ap_name.text()
                title = "Appoint a new administrator" if self.language == "English" else "Назначить нового администратора"
                
                if not name:
                    text = "Name are not specified" if self.language == "English" else "Имя не указано"
                elif len(name) < 5:
                    text = "The name must contain at least 5 characters" if self.language == "English" else "Имя должно содержать минимум 5 символов"
                elif name not in accts_name:
                    text = "This account was not found" if self.language == "English" else "Данная учётная запись не найдена"
                elif name == self.acct_name:
                     text = "You cannot change your admin status" if self.language == "English" else "Вы не можете изменить свой статус администратора"
                else:
                    result = next((item for item in accts if item[1] == name), None)
                    if result[2] == 0:
                        admin_status = 1
                        text = f"The account «{result[1]}» has been successfully assigned as an administrator" if self.language == "English" else f"Учетной записи «{result[1]}» успешно присвоены права администратора"
                        text_reply = "Do you really want to assign administrator rights to the account «{result[1]}»?" if self.language == "English" else "Вы действительно хотите присвоить учетной записи «{result[1]}» права администратора?"
                    else:
                        admin_status = 0
                        text = f"The account «{result[1]}» administrator rights have been successfully revoked" if self.language == "English" else f"Права администратора учетной записи «{result[1]}» были успешно отозваны"
                        text_reply = "Do you really want to revoke your account «{result[1]}» administrator rights?" if self.language == "English" else "Вы действительно хотите лишить учетную запись «{result[1]}» прав администратора?"
                    reply = QtWidgets.QMessageBox.question(self, title, text_reply, QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No, QtWidgets.QMessageBox.No)
                    if reply == QtWidgets.QMessageBox.Yes:    
                        db_run.set_admin(self.db_path, result[0], result[1], admin_status)
                        self.close_aside(1)
                QtWidgets.QMessageBox.information(self, title, text)
            
            # Создать аккаунт       
            elif (page_index == 3) and (page_name in ["Creating a new account", "Создать новый аккаунт"]):
                accts      = db_run.get_accounts(self.db_path)
                accts_name = [row[1] for row in accts]
                name     = self.ui.le_as1_prf_name.text()
                password = self.ui.le_as1_prf_pass.text()
                title = "Creating a new account" if self.language == "English" else "Создать новый аккаунт"

                if not name or not password:
                    text = "Name and/or password are not specified" if self.language == "English" else "Имя и/или пароль не указаны"
                elif len(name) < 5 or len(password) < 5:
                    text = "The name and password must contain at least 5 characters" if self.language == "English" else "Имя и пароль должны содержать минимум 5 символов"
                elif name in accts_name:
                    text = "This name is already in use" if self.language == "English" else "Данное имя уже используется"
                else:
                    text = "Account creation was successful" if self.language == "English" else "Успешное создание учётной записи"
                    db_run.add_account(self.db_path, name, password)
                    self.ui.le_as1_prf_name.clear()
                    self.close_aside(1)
                QtWidgets.QMessageBox.information(self, title, text)

            # Изменить пароль
            elif (page_index == 3) and (page_name in ["Change the password", "Изменить пароль"]):    
                password = self.ui.le_as1_prf_pass.text()
                title = "Change the passwordt" if self.language == "English" else "Изменить пароль"

                if not password:
                    text = "Password are not specified" if self.language == "English" else "Пароль не указан"
                elif len(password) < 5:
                    text = "The password must contain at least 5 characters" if self.language == "English" else "Пароль должен содержать минимум 5 символов"
                else:
                    text = "Successful account password change" if self.language == "English" else "Успешная смена пароля учетной записи"
                    db_run.change_password(self.db_path, self.acct_id, self.acct_name, password)
                    self.close_aside(1)
                    self.ui.le_as1_prf_name.setEnabled(True)
                    self.ui.le_as1_prf_name.clear()
                QtWidgets.QMessageBox.information(self, title, text)

            # Возврат приложения к стандартному виду
            self.ui.lb_as1_gr_name.clear()
            self.ui.le_as1_ap_name.clear()
            self.ui.le_as1_prf_pass.clear()
            if self.group_select != "Not selected":
                self.on_group_clicked(*self.group_select)
            if self.testcase_select != "Not selected":
                self.on_testcase_clicked(*self.testcase_select)    
            self._setup_variables()
            page_title = self.ui.lb_hdr_title.text()
            if page_title in ["Home", "Главная", "Algorithms", "Алгоритмы"]:
                pass
            elif page_title in ["Test groups", "Тестовые группы", "Favourites", "Избранное"]:
                self.display_elements("All")
            else:
                self.display_elements("Testcases")
            self.ui.lb_as1_tc_actRes_title.setText("Not selected")
            if self.ui.swget_aside2.isVisible():
                _close_aside(self, 2)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred while accepting the changes. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при принятии изменений. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)                    
            
    def handle_testcase_action(self, action):
        try:
            name_en, name_ru = action[0], action[1]

            # Если ничего не выбрано и операция не "Add"
            if self.testcase_select == "Not selected" and name_en != "Add":
                title = f"{name_en} test case"  if self.language == "English" else f"{name_ru} тест-кейс"
                text  = "No test case selected" if self.language == "English" else "Тест-кейс не выбран"
                QtWidgets.QMessageBox.information(self, title, text)
                self.testcase_select = "Not selected"
                return

            # Операция: Открытие
            elif name_en == "Open":
                if self.ui.swget_aside2.isVisible():
                    if self.language == "English":
                        QtWidgets.QMessageBox.information(self, "Open test case", "Before opening another test case, close the current one")
                    else:
                        QtWidgets.QMessageBox.information(self, "Открыть тест-кейс", "Прежде чем открыть другой тест-кейс, закройте текущий")
                else:
                    self.toggle_aside(2, 4, ("View test case", "Просмотр тест-кейса"), "list")
                    num = 6
                    for label in [self.ui.lb_as2_vtc_target_text, self.ui.lb_as2_vtc_precondition_text, self.ui.lb_as2_vtc_steps_text, self.ui.lb_as2_vtc_expRes_text, self.ui.lb_as2_vtc_actRes_text]:
                        label.setText(self.testcase_select[num])
                        num += 1
                    if self.testcase_select[11] == 0:
                        text = f"Successfully" if self.language == "English" else f"Успешно"
                        self.ui.lb_as2_vtc_status_text.setText(text)
                    else:
                        text = f"Unsuccessfully" if self.language == "English" else f"Безуспешно"
                        self.ui.lb_as2_vtc_status_text.setText(text)

                    if self.testcase_select[12] == "Not selected":
                        self.ui.bc_aside2_viewTestcase_5_actualResult_image_frame.hide()
                    else:
                        self.ui.bc_aside2_viewTestcase_5_actualResult_image_frame.show()
                        self.ui.lb_as2_vtc_actRes_image.setText(self.testcase_select[12].split("\\")[-1])
                return
            
            # Операция: Редактирование
            elif name_en == "Edit":
                if self.ui.swget_aside1.isVisible():
                    QtWidgets.QMessageBox.information(self, "title", "Before changing another test case, close the current one")
                else:
                    self.save_tc = self.testcase_select.copy()
                    num = 6
                    for text in [self.ui.pte_as1_tc_target, self.ui.pte_as1_tc_precondition, self.ui.pte_as1_tc_steps, self.ui.pte_as1_tc_expRes, self.ui.pte_as1_tc_actRes]:
                        text.clear()
                        text.insertPlainText(self.testcase_select[num])
                        num += 1
                    if self.testcase_select[11] == "Successfully":
                        self.ui.cbox_as1_tc_status.setCurrentIndex(0)
                    else:
                        self.ui.cbox_as1_tc_status.setCurrentIndex(1)
                    self.ui.lb_as1_tc_actRes_title.setText(self.testcase_select[12].split("\\")[-1])
                    self.toggle_aside(1, 1, ("Edit test case", "Изменить тест-кейс"), "folder")
                    
            # Операция: Добавление
            elif name_en == "Add":
                group_name = self.ui.lb_tc_name.text()
                group_id = db_run.get_group_id(self.db_path, self.acct_id, group_name)[0][0]
                testcases = db_run.get_testcases(self.db_path, self.acct_id, group_id, group_name)
                
                if len(testcases) > 49:
                    msg = ("There can be no more than 50 test cases in total" if self.language == "English" else "Всего может быть не более 50 тест-кейсов")
                    title = "Add test case" if self.language == "English" else "Добавить тест-кейс"
                    QtWidgets.QMessageBox.information(self, title, msg)
                else:
                    for text in [self.ui.pte_as1_tc_target, self.ui.pte_as1_tc_precondition, self.ui.pte_as1_tc_steps, self.ui.pte_as1_tc_expRes, self.ui.pte_as1_tc_actRes]:
                        text.clear()
                    self.group_operation = "Add"
                    self.toggle_aside(1, 1, ("Add test case",  "Добавить тест-кейс"), "folder-plus")
                    
            # Операция: Удаление
            elif name_en == "Delete":
                self.testcase_delete(self.acct_id, self.testcase_select[2], self.testcase_select[3], self.testcase_select[1], self.testcase_select[5])
                
            if self.testcase_select != "Not selected":
                self.on_testcase_clicked(*self.testcase_select)
            self._setup_variables()
            self.display_elements("Testcases")
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred while working with test cases. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при работе с тест-кейсами. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    def handle_image_action(self, action):
        try:
            # Операция: Открыть изображение
            if action == "Open":
                image = self.testcase_select[12]
                if image and image != "Not selected" and os.path.isfile(image):
                    os.startfile(image)
                else:
                    QtWidgets.QMessageBox.information(self, "Open Image" if self.language == "English" else "Открыть изображение", "Image not found or not selected" if self.language == "English" else "Изображение не выбрано или не найдено")
                
            # Операция: Добавить изображение
            elif action == "Add":
                title = self.ui.lb_as1_title.text()
                if title not in ["Add test case", "Добавить тест-кейс", "Edit test case", "Изменить тест-кейс"]:
                    return
                options = QtWidgets.QFileDialog.Options()
                filter_ = "Images (*.png *.jpg *.jpeg)"
                desktop_path = QtCore.QStandardPaths.writableLocation(QtCore.QStandardPaths.DesktopLocation)
                filepath, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Select Image" if self.language == "English" else "Выбрать изображение", desktop_path, filter_, options=options)
                if not filepath:
                    return
                self.image_select = filepath
                image_name = os.path.basename(filepath)
                self.ui.lb_as1_tc_actRes_title.setText(image_name)
            
            # Операция: Закрыть изображение
            elif action == "Close":
                self.image_select = "Not selected"
                self.ui.lb_as1_tc_actRes_title.setText("Not selected")
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred while working with images. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при работе с изображениями. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
        
    def testcase_delete(self, acct_id, group_id, testcase_id, ui_id, ui_name):
        is_english = self.language == "English"
        title = "Delete test case" if is_english else "Удалить тест-кейс"
        text = (f"Delete the test case «{ui_name} - {ui_id} (ID: {ui_id})»?" if is_english else f"Удалить тест-кейс «{ui_name} - {ui_id} (ID: {ui_id})»?")
        reply = QtWidgets.QMessageBox.question(self, title, text, QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No, QtWidgets.QMessageBox.No)
        if reply == QtWidgets.QMessageBox.Yes:
            db_run.testcase_delete(self.db_path, self.acct_id, group_id, testcase_id)
            if self.testcase_select[12] != "Not selected":
                os.remove(self.testcase_select[12])

    def ui_group_add(self, widget_id, acct_id, group_id, group_name, short_name, group_fave):
        try:
            if self.theme == "Light":
                color_num  = f"#f0f0f0"
                color_cont = f"#f5f5f5"
            else:
                color_num  = f"#262c37"
                color_cont = f"#2c323c"
            group_num = f"{widget_id:02}"
            gr_cont = ClickableWidget(self.ui.bc_main_groups_main_content)
            gr_cont.setMinimumSize(QtCore.QSize(0, 70))
            gr_cont.setMaximumSize(QtCore.QSize(16777215, 70))
            gr_cont.setStyleSheet(f"background-color: {color_num}; border-radius: 10px;")
            gr_cont.setObjectName(f"gr_cont_{widget_id}")
            gr_cont.clicked.connect(lambda: self.on_group_clicked(acct_id, widget_id, group_id, group_name, short_name, group_fave))
            gr_horLay = QtWidgets.QHBoxLayout(gr_cont)
            gr_horLay.setContentsMargins(15, 15, 15, 15)
            gr_horLay.setSpacing(15)
            gr_horLay.setObjectName(f"horizontalLayout_{widget_id}")
            gr_num = QtWidgets.QLabel(gr_cont)
            gr_num.setFixedSize(45, 45)
            border = "0px" if group_fave == 0 else "3px"
            gr_num.setStyleSheet(f"background-color: {color_cont}; border-radius: 10px; border: {border} solid #e9f141;")
            gr_num.setAlignment(QtCore.Qt.AlignCenter)
            gr_num.setObjectName(f"gr_num_{widget_id}")
            gr_num.setText(group_num)
            gr_horLay.addWidget(gr_num, 0, QtCore.Qt.AlignVCenter)
            gr_text = QtWidgets.QLabel(gr_cont)
            gr_text.setStyleSheet("border: 0px solid #f0f0f0;")
            gr_text.setObjectName(f"gr_text_{widget_id}")
            gr_text.setText(group_name)
            gr_horLay.addWidget(gr_text, 0, QtCore.Qt.AlignVCenter)
            gr_status = QtWidgets.QLabel(gr_cont)
            gr_status.setMinimumSize(QtCore.QSize(50, 20))
            gr_status.setMaximumSize(QtCore.QSize(250, 20))
            gr_status.setObjectName(f"gr_status_{widget_id}")
            testcases = db_run.get_testcases(self.db_path, acct_id, group_id, group_name)
            if not testcases:
                status_color = "#e1e1e1"
            else:
                statuses = [tc[10] for tc in testcases]
                suc, unsuc = statuses.count(0), statuses.count(1)
                if suc > unsuc:
                    status_color = "#88da65"
                elif unsuc > suc:
                    status_color = "#f55144"
                else:
                    status_color = "#f5f044"
            gr_status.setStyleSheet(f"background-color: {status_color}; border-radius: 10px; border: 0px solid #f0f0f0;")
            gr_horLay.addWidget(gr_status, 0, QtCore.Qt.AlignVCenter)
            self.groups_layout.addWidget(gr_cont)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when displaying the test group. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при отображении тестовой группы. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
    #! Добавление тест-кейса в определённую область
    def ui_testcase_add(self, widget_id, acct_id, group_id, testcase_id, group_name, short_name, target, precondition, steps, exp_result, act_result, status, image_name):
        try:
            if self.theme == "Light":
                color_num  = f"#f0f0f0"
                color_cont = f"#f5f5f5"
            else:
                color_num  = f"#262c37"
                color_cont = f"#2c323c"
            testcase_num = f"{widget_id:02}"
            tc_cont = ClickableWidget(self.ui.bc_main_testcase_main_content)
            tc_cont.setMinimumSize(QtCore.QSize(0, 70))
            tc_cont.setMaximumSize(QtCore.QSize(16777215, 70))
            tc_cont.setStyleSheet(f"background-color: {color_num}; border-radius: 10px;")
            tc_cont.setObjectName(f"tc_cont_{widget_id}")
            tc_cont.clicked.connect(lambda: self.on_testcase_clicked(acct_id, widget_id, group_id, testcase_id, group_name, short_name, target, precondition, steps, exp_result, act_result, status, image_name))
            tc_horLay = QtWidgets.QHBoxLayout(tc_cont)
            tc_horLay.setContentsMargins(15, 15, 15, 15)
            tc_horLay.setSpacing(15)
            tc_horLay.setObjectName(f"horizontalLayout_{widget_id}")
            tc_num = QtWidgets.QLabel(tc_cont)
            tc_num.setFixedSize(45, 45)
            tc_num.setAlignment(QtCore.Qt.AlignCenter)
            tc_num.setStyleSheet(f"background-color: {color_cont}; border-radius: 10px; border: 0px solid #f0f0f0;")
            tc_num.setObjectName(f"tc_num_{widget_id}")
            tc_num.setText(testcase_num)
            tc_horLay.addWidget(tc_num, 0, QtCore.Qt.AlignVCenter)
            tc_text = QtWidgets.QLabel(tc_cont)
            tc_text.setStyleSheet("border: 0px solid #f0f0f0;")
            tc_text.setObjectName(f"tc_text_{widget_id}")
            tc_text.setText(f"{short_name} - {widget_id}")
            tc_horLay.addWidget(tc_text, 0, QtCore.Qt.AlignVCenter)
            tc_status = QtWidgets.QLabel(tc_cont)
            tc_status.setMinimumSize(QtCore.QSize(50, 20))
            tc_status.setMaximumSize(QtCore.QSize(250, 20))
            tc_status.setObjectName(f"tc_status{widget_id}")
            status_color = "#88da65" if status == 0 else "#f55144"
            tc_status.setStyleSheet(f"background-color: {status_color}; border-radius: 10px; border: 0px solid #f0f0f0;")
            tc_horLay.addWidget(tc_status, 0, QtCore.Qt.AlignVCenter)
            self.testcases_layout.addWidget(tc_cont)
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when displaying the test case. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при отображении тест-кейса. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)                    
    #! Отслеживание нажатия на тестовую группу
    def on_group_clicked(self, acct_id, widget_id, group_id, group_name, short_name, group_fave):
        try:
            widget_select = f"#gr_cont_{widget_id}"
            current_selection = [int(acct_id), int(widget_id), int(group_id), str(group_name), str(short_name), int(group_fave)]
            if (self.group_select != "Not selected" and self.group_select[1] == int(widget_id) and self.group_select[3] == str(group_name)):
                self.group_select = "Not selected"
                self.ui.lb_gr_select_group.setText(self.group_select)
                border_width = 0
            else:
                self.group_select = current_selection
                self.ui.lb_gr_select_group.setText(f"ID: {widget_id}, Name: {group_name}")
                border_width = 3
            self.ui.bc_main_groups_main_content.setStyleSheet(f"{widget_select} {{border: {border_width}px solid #55aaff;}}")   
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when selecting the test group. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при выборе тестовой группы. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
    #! Отслеживание нажатия на тест-кейс
    def on_testcase_clicked(self, acct_id, widget_id, group_id, testcase_id, group_name, short_name, target, precondition, steps, exp_result, act_result, status, image_name):            
        try:
            widget_select = f"#tc_cont_{widget_id}"
            current_selection = [int(acct_id), int(widget_id), int(group_id), int(testcase_id), str(group_name), str(short_name), str(target), str(precondition), str(steps), str(exp_result), str(act_result), int(status), str(image_name)]
            if (self.testcase_select != "Not selected" and self.testcase_select[1] == int(widget_id) and self.testcase_select[5] == str(short_name)):
                self.testcase_select = "Not selected"
                self.ui.lb_tc_select_group.setText(self.testcase_select)
                border_width = 0
            else:
                self.testcase_select = current_selection
                self.ui.lb_tc_select_group.setText(f"ID: {widget_id}, Name: {short_name}")
                border_width = 3
            self.ui.bc_main_testcase_main_content.setStyleSheet(f"{widget_select} {{border: {border_width}px solid #55aaff;}}")                
        except Exception as e:
            if self.language == "English":
                title = "Error"
                text =  f"An error occurred when selecting the test case. Contact your system administrator\n\nError:\n{e}"
            else:
                title = "Ошибка"
                text = f"Произошла ошибка при выборе тест-кейса. Обратитесь к своему системному администратору\n\nОшибка:\n{e}"
            QtWidgets.QMessageBox.information(self, title, text)
#! Дополнительный класс приложения — отслеживания нажатия на тестовые группы и тест-кейсы        
class ClickableWidget(QtWidgets.QWidget):
    clicked = QtCore.pyqtSignal()
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setAttribute(QtCore.Qt.WA_StyledBackground, True)
    def mousePressEvent(self, event):
        self.clicked.emit()
        super().mousePressEvent(event)            
            
#! Запуск приложения   
if __name__ == "__main__":
    app = QtWidgets.QApplication([]) # Создание экземпляра приложения Qt
    application = TCMain() # Создание основного окна приложения
    application.show()     # Отображение окна
    sys.exit(app.exec())   # Запуск главного цикла приложения и выход из программы при завершении
