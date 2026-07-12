from PyQt5 import QtCore, QtGui, QtWidgets


def toggle_aside(main, aside_index, page_index, page_name, page_icon):
    """
    Открывает/закрывает боковую панель (aside) с контентом.
    Может показывать две панели (1 и 2).

    :param main: Экземпляр главного окна
    :param aside_index: 1 или 2, определяет, какую панель менять
    :param page_index: Индекс страницы QStackedWidget внутри aside
    :param page_name: Tuple ("English", "Russian") - названия для панели
    :param page_icon: Имя иконки для отображения
    """
    # Скрываем главное меню, если открыто
    if main.ui.area_menu.width() != 93:
        from modules.menu_actions import toggle_menu
        toggle_menu(main)

    # Определяем элементы aside
    cont  = main.ui.area_aside1  if aside_index == 1 else main.ui.area_aside2
    swget = main.ui.swget_aside1 if aside_index == 1 else main.ui.swget_aside2
    title = main.ui.lb_as1_title if aside_index == 1 else main.ui.lb_as2_title
    icon  = main.ui.lb_as1_icon  if aside_index == 1 else main.ui.lb_as2_icon

    screen        = QtWidgets.QDesktopWidget()
    screen_width  = screen.screenGeometry().width()
    screen_height = screen.availableGeometry().height()

    current_width = main.width()
    is_maximized  = main.isMaximized()
    
##    print(f"swget.currentIndex() : {swget.currentIndex()}")
##    print(f"page_index           : {page_index}\n")
##    print(f"title.text()         : {title.text()}")
##    print(f"page_name            : {page_name}\n")
        
    if not cont.isVisible():
        new_width = current_width + 350
        cont.show()
        main.ui.bc_main_groups_main_content.setEnabled(False)
        main.ui.bc_main_testcase_main_content.setEnabled(False)
    elif aside_index == 1 and swget.currentIndex() == 0 and page_index == 0:
        main.ui.lb_as1_gr_name.clear()
        
        title_text = title.text()
        new_page = page_name[0]
        togglable_pairs = {
            frozenset({"Add test group", "Edit test group"}),
            frozenset({"Добавить тестовую группу", "Изменить тестовую группу"}),
        }
        current_pair = frozenset({title_text, new_page})
        if current_pair in togglable_pairs:
            new_width = current_width
        else:
            new_width = current_width - 350
            main.ui.bc_main_groups_main_content.setEnabled(True)
            main.ui.bc_main_testcase_main_content.setEnabled(True)
            cont.hide() 
    elif swget.currentIndex() != page_index:
        new_width = current_width
    else:   
        new_width = current_width - 350
        main.ui.bc_main_groups_main_content.setEnabled(True)
        main.ui.bc_main_testcase_main_content.setEnabled(True)
        cont.hide()
    
    if is_maximized:
        vis1 = main.ui.area_aside1.isVisible()
        vis2 = main.ui.area_aside2.isVisible()
        main.setMinimumWidth(1600 if vis1 and vis2 else 1250 if vis1 or vis2 else 900)
    else:
        if new_width >= screen_width:
            main.showMaximized()
        else:
            main.setMinimumWidth(new_width)
            main.resize(new_width, main.height())
            main.move((screen_width - new_width) // 2, (screen_height - main.height()) // 2)

    swget.setCurrentIndex(page_index)
    lang_is_en = main.language in ("English", "Английский")
    title.setText(page_name[0] if lang_is_en else page_name[1])
    color = "dark" if main.theme == "Light" else "gray"
    icon_path = f":/{color}/icons 24px/{color}/{color} {page_icon}.svg"
    icon.setPixmap(QtGui.QPixmap(icon_path))


def close_aside(main, aside_index):
    """
    Закрывает боковую панель (aside) и корректирует размер главного окна.

    :param main: Экземпляр главного окна
    :param aside_index: 1 или 2 для выбора панели
    """
    # Скрываем главное меню, если открыто
    if main.ui.area_menu.width() != 93:
        from modules.menu_actions import toggle_menu
        toggle_menu(main)

    cont = main.ui.area_aside1 if aside_index == 1 else main.ui.area_aside2
    cont.hide()

    main.ui.bc_main_groups_main_content.setEnabled(True)
    main.ui.bc_main_testcase_main_content.setEnabled(True)
            
    is_maximized  = main.isMaximized()
    screen        = QtWidgets.QDesktopWidget()
    screen_width  = screen.screenGeometry().width()
    screen_height = screen.availableGeometry().height()

    if is_maximized:
        visible_count = sum([main.ui.area_aside1.isVisible(), main.ui.area_aside2.isVisible()])
        min_map = {2: 1600, 1: 1250, 0: 900}
        main.setMinimumWidth(min_map[visible_count])
    else:
        new_width = main.width() - 350
        main.setMinimumWidth(new_width)
        main.resize(new_width, main.height())
        main.move((screen_width - new_width) // 2, (screen_height - main.height()) // 2)
