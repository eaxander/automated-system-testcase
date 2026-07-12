from PyQt5 import QtCore, QtGui, QtWidgets


def toggle_body(main, page_index, page_name):
    """
    Переключает центральную область (body) на заданную страницу и обновляет заголовки и кнопки.

    :param main: Экземпляр главного окна
    :param page_index: Индекс страницы в QStackedWidget
    :param page_name: Кортеж ("English", "Russian") названия страницы
    """
    # Если меню раскрыто, спрятать его
    if main.ui.area_menu.width() != 93:
        from modules.menu_actions import toggle_menu
        toggle_menu(main)

    main.ui.swget_main.setCurrentIndex(page_index)

    # Обработка страницы "Test groups" / "Favourites"
    if page_index == 1:
        is_favourites = page_name[0] == "Favourites"
        for btn in main.btn_fave:
            btn.setVisible(not is_favourites)

        title = page_name[0] if main.language in ("English", "Английский") else page_name[1]
        main.ui.lb_gr_title.setText(title.upper())

    # Показ кнопок админки при соответствующих правах
    is_admin = int(main.acct_admin) != 0
    for btn in main.btn_admin:
        btn.setVisible(is_admin)

    # Установка заголовка страницы
    header = page_name[0] if main.language in ("English", "Английский") else page_name[1]
    main.ui.lb_hdr_title.setText(header)
