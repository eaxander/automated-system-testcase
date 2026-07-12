from PyQt5 import QtCore, QtGui, QtWidgets


def change_language(main, language):

    if language == "Russian":
        #! Window
        window_title = "Автоматизированная система «Тест-кейс»"

        #! Main Menu
        mm_home     = "Главная"
        mm_groups   = "Тестовые группы"
        mm_fave     = "Избранное"
        mm_algo     = "Алгоритмы"
        mm_testcase = "Тест-кейс"

        mm_tt_menu   = "Переключение главного меню"
        mm_tt_home   = "Открыть основную страницу «Главная»"
        mm_tt_groups = "Открыть основную страницу «Тестовые группы»"
        mm_tt_fave   = "Открыть основную страницу «Избранное»"
        mm_tt_algo   = "Открыть основную страницу «Алгоритмы»"

        #! Header
        hr_tt_apanel   = "Открыть дополнительную область «Панель администрирования»"
        hr_tt_profile  = "Открыть дополнительную область «Профиль»"
        hr_tt_ref      = "Открыть дополнительную область «Справка»"
        hr_tt_settings = "Открыть дополнительную область «Настройки»"        

        #! Reference
        rf_userManual     = "Вы можете найти ответы на любые вопросы в "
        rf_btn_userManual = "руководстве по эксплуатации"
        rf_tt_userManual  = "Открыть «Руководство по эксплуатации» в PDF-формате"

        #! Footer
        fr_tt_company = "Разработчик программного продукта"
        fr_tt_version = "Версия программного продукта"

        #! Home
        hm_title    = "ГЛАВНАЯ"
        hm_s1_title = "Цель программного продукта «Автоматизированная система «Тест-кейс»"
        hm_s2_title = "Краткая информация об определении тест-кейса"
        hm_s1_text  = "Автоматизированная система «Тест-Кейс» – это удобная программа для создания, хранения и редактирования тестов, предназначенных для проверки работы программ и приложений. С её помощью можно объединять тесты в группы, отмечать важные сценарии, сохранять результаты в документ и легко управлять всей структурой тестирования.\n\nПрограмма поддерживает регистрацию и вход в аккаунт, а также предоставляет разные уровни доступа для пользователей и администраторов. Встроены функции настройки внешнего вида, смены языка, а также справочные материалы.\n\nВсе данные хранятся на компьютере пользователя, без необходимости подключения к Интернету, что обеспечивает безопасность и удобство использования.\n\nАвтоматизированная система «Тест-Кейс» подойдёт как для начинающих, так и для опытных специалистов, которым важно организовать процесс тестирования просто и эффективно."
        hm_s2_text  = "Тест-кейс – заранее подготовленный набор шагов, условий и ожидаемых результатов, предназначенный для тестирования определенной функциональности программного продукта. Он включает описание входных данных, последовательности действий и критериев успешного завершения.\n\nТест-кейс используются в процессе тестирования для выявления ошибок, оценки производительности системы и обеспечения соответствия требованиям. Они помогают стандартизировать проверку и упростить воспроизведение обнаруженных дефектов."

        #! Testing group
        gr_title  = "ТЕСТОВЫЕ ГРУППЫ"
        gr_cp     = "Панель управления"
        gr_select = "Выбранной тестовой группой является "
        gr_info   = "Панель управления предоставляет возможность работать с тестовыми группами: наведите курсор на одну из кнопок на панели управления, чтобы получить ее описание. Более подробная информация приведена в соответствующем разделе руководства по эксплуатации"

        gr_cp_fave   = "Назначить или убрать выбранную тестовую группу в качестве избранной"
        gr_cp_open   = "Открыть выбранную тестовую группу"
        gr_cp_save   = "Сохранить выбранную тестовую группу в формате Microsoft Word"
        gr_cp_add    = "Добавить новую тестовую группу"
        gr_cp_edit   = "Изменить выбранную тестовую группу"
        gr_cp_delete = "Удалить выбранную тестовую группу"
        
        #! Favourites
        fave_title = "ИЗБРАННОЕ"

        #! Test case
        tc_select = "Выбранным тест кейсом является "
        tc_info   = "Панель управления предоставляет возможность работать с тест-кейсами: наведите курсор на одну из кнопок на панели управления, чтобы получить ее описание. Более подробная информация приведена в соответствующем разделе руководства по эксплуатации"

        tc_cp_open   = "Открыть выбранный тест-кейс"
        tc_cp_add    = "Добавить новый тест-кейс"
        tc_cp_edit   = "Изменить выбранный тест-кейс"
        tc_cp_delete = "Удалить выбранный тест-кейс"

        #! Algorithms
        algo_title  = "Оценка сложности алгоритма"
        algo_input  = """# Введите свой код здесь и нажмите на кнопку ниже
        def fib(n):
            p2, p1 = 0, 1
            for i in range(n):
                p2, p1 = p1, p2 + p1
            return p2"""
        algo_output = "Здесь будет показан результат анализа сложности"

        algo_analyze = "Анализ"
        algo_clear   = "Очистить"
        algo_save    = "Сохранить"
        algo_history = "Загрузить из Python файла"

        algo_analyze_ = "Анализ введённого алгоритма"
        algo_clear_   = "Очистить поля ввода и вывода"
        algo_save_    = "Сохраните данный результат в формате Microsoft Word"
        algo_history_ = "Загрузить алгоритм из Python файла"

        #! Aside 1 and Aside 2 - Buttons
        as12_close = "Закрыть данную дополнительную область"

        as1_apply  = "Принять"
        as1_cancel = "Отменить"

        as1_apply_  = "Принять текущие изменения"
        as1_cancel_ = "Отменить текущие изменения"

        #! Create / Edit Test groups
        create_gr_title = "Введите название тестовой группы"
        create_gr_info  = "Примечание:\nНазвание тестовой группы может содержать следующие элементы:\n\n> Буквы латиницы и кириллицы\n> Числа в диапазоне от 0 до 9\n> Длина от 25 до 50 символов"

         #! Create / Edit Test case
        create_tc_title = "Заполните все поля ниже данными для создания или редактирования тест-кейса"

        create_tc_target        = "Цель"
        create_tc_prescondition = "Предусловие"
        create_tc_steps         = "Шаги"
        create_tc_expRes        = "Ожидаемый результат"
        create_tc_actRes        = "Фактический результат"
        create_tc_status        = "Статус"

        create_tc_target_        = "Введите цель для тест-кейса"
        create_tc_prescondition_ = "Введите предусловие для тест-кейса"
        create_tc_steps_         = "Введите шаги для тест-кейса"
        create_tc_expRes_        = "Введите ожидаемый результат для тест-кейса"
        create_tc_actRes_        = "Введите фактический результат для тест-кейса"
        
        image_add   = "Добавить изображение"
        image_close = "Удалить выбранное изображение"

        status_suc   = "Успешно"
        status_unsuc = "Безуспешно"

        #! Appoint Admin
        ap_title = "Вы должны ввести имя учётной записи, чтобы назначить её администратором"
        ap_name  = "Введите имя учетной записи"
        ap_text  = "Чтобы назначить эту учетную запись администратором, нажмите на кнопку «Применить«. А чтобы отменить эту операцию, нажмите кнопку «Отмена»"

        #! Create Account
        cr_acct_title = "Чтобы зарегистрировать новую учётную запись, Вы должны ввести следующую информацию:"
        cr_acct_name  = "Введите имя учётной записи"
        cr_acct_pass  = "Введите пароль учётной записи"
        cr_acct_text  = "Примечание:\nНазвание для входа в систему и пароль могут содержать следующие элементы:\n\n> Латинские буквы\n> Числа в диапазоне от 0 до 9\n> Длина от 5 до 25 символов\n\nПароль также может содержать следующие элементы:\n\n> Специальные символы (!, ?, @, #, $, %, +, -, _)"

        #! History
        save_history_title = "Выберите одну или несколько учётных записей, чтобы сохранить историю оценки сложности их алгоритма"

        #! Admin Panel
        ap_appoint = "Назначить администратора"
        ap_create  = "Созать учётную запись"
        ap_fave    = "Убрать все избранные группы"

        ap_appoint_ = "Назначить учётную запись в качестве администратора"
        ap_create_  = "Создать новую учётную запись"
        ap_fave_    = "Убрать все избранные тестовые группы"

        #! Profile
        ptf_hello   = "Привет, "
        ptf_id      = "ID Вашей учётной записи: "
        ptf_text    = "Чтобы сменить пароль, при необходимости нажмите кнопку «Изменить пароль». А чтобы выйти из своей учетной записи, нажмите кнопку «Выйти»"
        ptf_pass    = "Изменить пароль"
        ptf_logout  = "Выход"
        prf_pass_   = "Изменить пароль учётной записи"
        prf_logout_ = "Выход из учетной записи"

        #! Reference
        ref_manual  = "Руководство по эксплуатации"
        ref_program = "О программе"
        ref_author  = "Об авторе"

        ref_manual_  = "Открыть «Руководство по эксплуатации» в PDF-формате"
        ref_program_ = "Открыть информацию о программе"
        ref_author_  = "Открыть информацию об авторе"

        #! Settings
        nn_set    = "Настройки"
        stg_lang  = "Язык"
        stg_theme = "Тема"

        lang_ru  = "Русский "
        lang_eng = "Английский "

        lang_ru_  = "Изменить язык приложения на русский"
        lang_eng_ = "Изменить язык приложения на английский"
        theme_    = "Изменить тему приложения"

        #! View Test case
        vtc_title = "Все поля с данными тест-кейса приведены ниже"
        vtc_target      = "Цель"
        vtc_preconditin = "Предусловие"
        vtc_steps       = "Шаги"
        vtc_expRes      = "Ожидаемый результат"
        vtc_actRes      = "Фактический результат"
        vtc_status      = "Статус"
        vtc_image       = "Открыть изображение в полноэкранном режиме"

    else:
        #! Window
        window_title = "Automated system «TestСase»"

        #! Main Menu
        mm_home     = "Home"
        mm_groups   = "Test groups"
        mm_fave     = "Favourites"
        mm_algo     = "Algorithms"
        mm_testcase = "Test case"

        mm_tt_menu   = "Switching the main menu"
        mm_tt_home   = "Open the main page «Home»"
        mm_tt_groups = "Open the main page «Test groups»"
        mm_tt_fave   = "Open the main page «Favourites»"
        mm_tt_algo   = "Open the main page «Algorithms»"

        #! Header
        hr_tt_apanel   = "Open an additional area «Admin panel»"
        hr_tt_profile  = "Open an additional area «Profile»"
        hr_tt_ref      = "Open an additional area «Reference»"
        hr_tt_settings = "Open an additional area «Settings»"

        #! Reference
        rf_userManual     = "You can find the answer to any question in "
        rf_btn_userManual = "the user manual"
        rf_tt_userManual  = "Open «User manual» in PDF format"

        #! Footer
        fr_tt_company = "Software Product Developer"
        fr_tt_version = "Software Product Version"
    
        #! Home
        hm_title    = "HOME"
        hm_s1_title = "The purpose of the software product is the automated system «TestCase»"
        hm_s2_title = "Brief information about the definition of a test case"
        hm_s1_text  = "The automated Test Case system is a convenient program for creating, storing and editing tests designed to verify the operation of programs and applications. It allows you to group tests, mark important scenarios, save results to a document, and easily manage the entire testing structure.\n\nThe program supports account registration and login, and provides different access levels for users and administrators. Built-in functions for customizing the appearance, changing the language, as well as reference materials.\n\nAll data is stored on the user's computer, without the need for an Internet connection, which ensures security and ease of use.\n\nThe automated Test Case system is suitable for both beginners and experienced professionals who need to organize the testing process simply and efficiently."
        hm_s2_text  = "A test case is a pre-prepared set of steps, conditions, and expected results designed to test a specific functionality of a software product. It includes a description of the input data, the sequence of actions, and the criteria for successful completion.\n\nTest cases are used in the testing process to identify errors, evaluate system performance, and ensure compliance with requirements. They help to standardize the inspection and simplify the reproduction of defects found."        

        #! Testing group
        gr_title  = "TEST GROUPS"
        gr_cp     = "The control panel"
        gr_select = "The selected test group is "
        gr_info   = "The control panel provides an opportunity to work with test groups: hover over one of the buttons on the control panel to get its description. More detailed information is provided in the corresponding section of the operating manual"

        gr_cp_fave   = "Assign or delete the selected test group as favorites"
        gr_cp_open   = "Open the selected test group"
        gr_cp_save   = "Save the selected test group in Microsoft Word format"
        gr_cp_add    = "Add a new test group"
        gr_cp_edit   = "Change the selected test group"
        gr_cp_delete = "Delete the selected test group"

        #! Favourites
        fave_title = "FAVOURITES"

        #! Test case
        tc_select = "The selected test case is "
        tc_info   = "The control panel provides an opportunity to work with test cases: hover over one of the buttons on the control panel to get its description. More detailed information is provided in the corresponding section of the operating manual"

        tc_cp_open   = "Open the selected test case"
        tc_cp_add    = "Add a new test case"
        tc_cp_edit   = "Change the selected test case"
        tc_cp_delete = "Delete the selected test case"

        #! Algorithms
        algo_title  = "Estimation of algorithm complexity"
        algo_input  = """# Enter your code here and click the button below
        def fib(n):
            p2, p1 = 0, 1
            for i in range(n):
                p2, p1 = p1, p2 + p1
            return p2"""
        algo_output = "The complexity analysis will be displayed here"

        algo_analyze = "Analyze"
        algo_clear   = "Clear"
        algo_save    = "Save"
        algo_history = "Upload from a Python file"

        algo_analyze_ = "Analysis of the entered program code"
        algo_clear_   = "Clear the input and output fields"
        algo_save_    = "Save this result in Microsoft Word format"
        algo_history_ = "Upload the algorithm from a Python file"

        #! Aside 1 and Aside 2 - Buttons
        as12_close = "Close this additional area"

        as1_apply  = "Apply"
        as1_cancel = "Cancel"

        as1_apply_  = "Accept current changes"
        as1_cancel_ = "Undo current changes"

         #! Create / Edit Test groups
        create_gr_title = "Enter the name of the test group"
        create_gr_info  = "Note:\nThe name of the test group may contain the following elements:\n\n> Latin and Cyrillic letters\n> Numbers range from 0 to 9\n> Length from 25 to 50 characters"
        
        #! Create / Edit Test case
        create_tc_title = "Fill in all the fields below with the data to create or edit a test case"

        create_tc_target        = "Target"
        create_tc_prescondition = "Precondition"
        create_tc_steps         = "Steps"
        create_tc_expRes        = "Expected result"
        create_tc_actRes        = "Actual result"
        create_tc_status        = "Status"

        create_tc_target_        = "Enter the target for the test case"
        create_tc_prescondition_ = "Enter a precondition for the test case"
        create_tc_steps_         = "Enter the steps for the test case"
        create_tc_expRes_        = "Enter the expected result for the test case"
        create_tc_actRes_        = "Enter the actual result for the test case"
        
        image_add   = "Add an image"
        image_close = "Delete the selected image"

        status_suc   = "Successfully"
        status_unsuc = "Unsuccessfully"

        #! Appoint Admin
        ap_title = "You must enter the account name to appoint it as an administrator"
        ap_name  = "Enter the account name"
        ap_text  = "To assign this account as an administrator, click on the «Apply« button. And in order to cancel this operation, click the «Cancel» button"

        #! Create Account
        cr_acct_title = "To register a new account, you must enter the following information:"
        cr_acct_name  = "Enter the account name"
        cr_acct_pass  = "Enter the account password"
        cr_acct_text  = "Note:\nThe name of the login and password may contain the following elements:\n\n> Latin letters\n> Numbers range from 0 to 9\n> Length from 5 to 25 characters\n\nThe password may also contain the following elements:\n\n> Special characters (!, ?, @, #, $, %, +, -, _)"

        #! History
        save_history_title = "Select one or more accounts in order to save their algorithm complexity assessment history"

        #! Admin Panel
        ap_appoint = "Appoint a new administrator"
        ap_create  = "Creating a new account"
        ap_fave    = "Remove all favourites groups"

        ap_appoint_ = "Assign an account as an administrator"
        ap_create_  = "Create a new account"
        ap_fave_    = "Remove all favourites test groups"

        #! Profile
        ptf_hello   = "Hello, "
        ptf_id      = "Your account ID: "
        ptf_text    = "To change your password, click the «Change Password» button if necessary. And to log out of your account, click the «Log out» button"
        ptf_pass    = "Change the password"
        ptf_logout  = "Log out"

        prf_pass_   = "Change account password"
        prf_logout_ = "Log out of your account"

        #! Reference
        ref_manual  = "User manual"
        ref_program = "About the program"
        ref_author  = "About the author"

        ref_manual_  = "Open «User manual» in PDF format"
        ref_program_ = "Open information about the program"
        ref_author_  = "Open information about the author"

        #! Settings
        nn_set    = "Settings"
        stg_lang  = "Language"
        stg_theme = "Theme"

        lang_ru  = "Russian "
        lang_eng = "English "

        lang_ru_  = "Change the app language to Russian"
        lang_eng_ = "Change the app language to English"
        theme_    = "Change the app's theme"

        #! View Test case
        vtc_title = "All the fields with the test case data are shown below"
        vtc_target      = "Target"
        vtc_preconditin = "Precondition"
        vtc_steps       = "Steps"
        vtc_expRes      = "Expected result"
        vtc_actRes      = "Actual result"
        vtc_status      = "Status"
        vtc_image       = "Open an image in full-screen mode"
    
    #! Window
    main.setWindowTitle(window_title)
    main.ui.lb_as2_title.setText(nn_set)
    
    #! Current Page
    page_body = main.ui.swget_main.currentIndex()
    page_name = main.ui.lb_gr_title.text()
    if page_body == 0:
        main.ui.lb_hdr_title.setText(mm_home)
        main.ui.lb_hm_title.setText(hm_title)
    elif page_body == 1 and page_name in ["TEST GROUPS", "ТЕСТОВЫЕ ГРУППЫ"]:
        main.ui.lb_hdr_title.setText(mm_groups)
        main.ui.lb_gr_title.setText(gr_title)
    elif page_body == 1 and page_name in ["FAVOURITES", "ИЗБРАННОЕ"]:
        main.ui.lb_hdr_title.setText(mm_fave)
        main.ui.lb_gr_title.setText(fave_title)
    elif page_body == 2:
        main.ui.lb_hdr_title.setText(mm_testcase)
    elif page_body == 3:
        main.ui.lb_hdr_title.setText(mm_algo)
        
    #! Main Menu
    main.ui.btn_mn_home.setText  (mm_home)
    main.ui.btn_mn_group.setText (mm_groups)
    main.ui.btn_mn_fave.setText  (mm_fave)
    main.ui.btn_mn_algo.setText  (mm_algo)

    main.ui.btn_mn_menu.setToolTip  (mm_tt_menu)
    main.ui.btn_mn_home.setToolTip  (mm_tt_home)
    main.ui.btn_mn_group.setToolTip (mm_tt_groups)
    main.ui.btn_mn_fave.setToolTip  (mm_tt_fave)
    main.ui.btn_mn_algo.setToolTip  (mm_tt_algo)

    #! Header
    main.ui.btn_hdr_apanel.setToolTip   (hr_tt_apanel)
    main.ui.btn_hdr_profile.setToolTip  (hr_tt_profile)
    main.ui.btn_hdr_ref.setToolTip      (hr_tt_ref)
    main.ui.btn_hdr_settigns.setToolTip (hr_tt_settings)

    #! Reference
    main.ui.lb_ref_manual.setText     (rf_userManual)
    main.ui.btn_ref_manual.setText    (rf_btn_userManual)
    main.ui.btn_ref_manual.setToolTip (rf_tt_userManual)
    
    main.ui.lb_cm_manual.setText     (rf_userManual)
    main.ui.btn_cm_manual.setText    (rf_btn_userManual)
    main.ui.btn_cm_manual.setToolTip (rf_tt_userManual)

    #! Footer
    main.ui.body_footer_lb_company.setToolTip (fr_tt_company)
    main.ui.body_footer_lb_version.setToolTip (fr_tt_version)
    
    #! Home
    main.ui.lb_hm_title.setText    (hm_title)
    main.ui.lb_hm_s1_title.setText (hm_s1_title)
    main.ui.lb_hm_s1_text.setText  (hm_s1_text)
    main.ui.lb_hm_s2_title.setText (hm_s2_title)
    main.ui.lb_hm_s2_text.setText  (hm_s2_text)

    #! Test groups
    main.ui.lb_gr_title.setText        (gr_title)
    main.ui.lb_gr_cp_title.setText     (gr_cp)
    main.ui.lb_gr_select_title.setText (gr_select)
    main.ui.lb_group_info.setText      (gr_info)

    main.ui.btn_gr_cp_fave.setToolTip   (gr_cp_fave)
    main.ui.btn_gr_cp_open.setToolTip   (gr_cp_open)
    main.ui.btn_gr_cp_save.setToolTip   (gr_cp_save)
    main.ui.btn_gr_cp_add.setToolTip    (gr_cp_add)
    main.ui.btn_gr_cp_edit.setToolTip   (gr_cp_edit)
    main.ui.btn_gr_cp_delete.setToolTip (gr_cp_delete)

    #! Test case
    main.ui.lb_tc_title.setText        (gr_title)
    main.ui.lb_tc_cp_title.setText     (gr_cp)
    main.ui.lb_tc_select_title.setText (tc_select)
    main.ui.lb_testcase_info.setText   (tc_info)

    main.ui.btn_tc_cp_open.setToolTip   (tc_cp_open)
    main.ui.btn_tc_cp_add.setToolTip    (tc_cp_add)
    main.ui.btn_tc_cp_edit.setToolTip   (tc_cp_edit)
    main.ui.btn_tc_cp_delete.setToolTip (tc_cp_delete)

    #! Algorithms
    main.ui.lb_al_title.setText (algo_title)
    
    main.ui.pte_al_input.setPlaceholderText  (algo_input)
    main.ui.pte_al_output.setPlaceholderText (algo_output)

    main.ui.btn_al_analyze.setText (algo_analyze)
    main.ui.btn_al_clear.setText   (algo_clear)
    main.ui.btn_al_save.setText    (algo_save)
    main.ui.btn_al_history.setText (algo_history)
    
    main.ui.btn_al_analyze.setToolTip (algo_analyze_)
    main.ui.btn_al_clear.setToolTip   (algo_clear_)
    main.ui.btn_al_save.setToolTip    (algo_save_)
    main.ui.btn_al_history.setToolTip (algo_history_)

    #! Aside 1 and Aside 2 - Buttons
    main.ui.btn_as1_close.setToolTip (as12_close)
    main.ui.btn_as2_close.setToolTip (as12_close)

    main.ui.btn_as1_apply.setText  (as1_apply)
    main.ui.btn_as1_cancel.setText (as1_cancel)
    
    main.ui.btn_as1_apply.setToolTip  (as1_apply_)
    main.ui.btn_as1_cancel.setToolTip (as1_cancel_)

    #! Create / Edit Test groups
    main.ui.lb_as1_gr_title.setText (create_gr_title)
    main.ui.lb_as1_gr_text.setText  (create_gr_info)
    
    main.ui.lb_as1_gr_name.setPlaceholderText (create_gr_title)

    #! Create / Edit Test case
    main.ui.lb_as1_tc_title.setText (create_tc_title)

    main.ui.lb_as1_tc_target.setText        (create_tc_target)
    main.ui.lb_as1_tc_prescondition.setText (create_tc_prescondition)
    main.ui.lb_as1_tc_steps.setText         (create_tc_steps)
    main.ui.lb_as1_tc_expRes.setText        (create_tc_expRes)
    main.ui.lb_as1_tc_actRes.setText        (create_tc_actRes)
    main.ui.lb_as1_tc_status.setText        (create_tc_status)
    
    main.ui.pte_as1_tc_target.setPlaceholderText       (create_tc_target_)
    main.ui.pte_as1_tc_precondition.setPlaceholderText (create_tc_prescondition_)
    main.ui.pte_as1_tc_steps.setPlaceholderText        (create_tc_steps_)
    main.ui.pte_as1_tc_expRes.setPlaceholderText       (create_tc_expRes_)
    main.ui.pte_as1_tc_actRes.setPlaceholderText       (create_tc_actRes_)
    
    main.ui.btn_as1_tc_actRes_image.setToolTip (image_add)
    main.ui.btn_as1_tc_actRes_close.setToolTip (image_close)

    main.ui.cbox_as1_tc_status.setItemText (0, status_suc)
    main.ui.cbox_as1_tc_status.setItemText (1, status_unsuc)

    #! Appoint Admin
    main.ui.lb_as1_ap_title.setText (ap_title)
    main.ui.lb_as1_ap_text.setText  (ap_text)
    
    main.ui.le_as1_ap_name.setPlaceholderText (ap_name)    

    #! Create Account
    main.ui.lb_as1_prf_title.setText (cr_acct_title)
    main.ui.lb_as1_prf_name.setText  (cr_acct_name)
    main.ui.lb_as1_prf_pass.setText  (cr_acct_pass)
    main.ui.lb_as1_prf_text.setText  (cr_acct_text)
    
    main.ui.le_as1_prf_name.setPlaceholderText (cr_acct_name)    
    main.ui.le_as1_prf_pass.setPlaceholderText (cr_acct_pass) 

    #! History
    main.ui.lb_as1_sal_title.setText (save_history_title)

    #! Admin Panel
    main.ui.btn_as2_ap_appAdmin.setText      (ap_appoint)
    main.ui.btn_as2_ap_createAccount.setText (ap_create)
    main.ui.btn_as2_ap_rmFaveGroups.setText  (ap_fave)

    main.ui.btn_as2_ap_appAdmin.setToolTip      (ap_appoint_)
    main.ui.btn_as2_ap_createAccount.setToolTip (ap_create_)
    main.ui.btn_as2_ap_rmFaveGroups.setToolTip  (ap_fave_)

    #! Profile
    main.ui.lb_as2_prf_hello.setText  (ptf_hello)
    main.ui.lb_as2_prf_textId.setText (ptf_id)
    main.ui.lb_as2_prf_text.setText   (ptf_text)    

    main.ui.btn_as2_prf_changePass.setText (ptf_pass)
    main.ui.btn_as2_prf_logOut.setText     (ptf_logout)

    main.ui.btn_as2_prf_changePass.setToolTip (prf_pass_)
    main.ui.btn_as2_prf_logOut.setToolTip     (prf_logout_)

    #! Reference
    main.ui.btn_as2_ref_manual.setText  (ref_manual)
    main.ui.btn_as2_ref_program.setText (ref_program)
    main.ui.btn_as2_ref_author.setText  (ref_author)

    main.ui.btn_as2_ref_manual.setToolTip  (ref_manual_)
    main.ui.btn_as2_ref_program.setToolTip (ref_program_)
    main.ui.btn_as2_ref_author.setToolTip  (ref_author_)

    #! Settings
    main.ui.lb_as2_stg_lang_text.setText  (stg_lang)
    main.ui.lb_as2_stg_theme_text.setText (stg_theme)

    main.ui.btn_as2_stg_lang_rus.setText (lang_ru)
    main.ui.btn_as2_stg_lang_eng.setText (lang_eng)

    main.ui.btn_as2_stg_lang_rus.setToolTip (lang_ru_)
    main.ui.btn_as2_stg_lang_eng.setToolTip (lang_eng_)
    main.ui.cbox_as2_stg_theme.setToolTip   (theme_)

    #! View Test case
    main.ui.lb_as2_vtc_title.setText  (vtc_title)
    
    main.ui.lb_as2_vtc_target_title.setText       (vtc_target)
    main.ui.lb_as2_vtc_precondition_title.setText (vtc_preconditin)
    main.ui.lb_as2_vtc_steps_title.setText        (vtc_steps)
    main.ui.lb_as2_vtc_expRes_title.setText       (vtc_expRes)
    main.ui.lb_as2_vtc_actRes_title.setText       (vtc_actRes)
    main.ui.lb_as2_vtc_status_title.setText       (vtc_status)
    
    main.ui.btn_as2_vtc_actRes_image.setToolTip (vtc_image)







    
