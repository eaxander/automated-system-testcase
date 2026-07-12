from PyQt5 import QtCore, QtGui, QtWidgets


def toggle_menu(main):
    """
    Раскрывает или скрывает боковое меню приложения.
    При ширине 93px раскрывается до 255px и наоборот."""
    current_width = main.ui.area_menu.width()
    new_width = 255 if current_width == 93 else 93
    # Сохраняем анимацию в атрибуте main, чтобы она не удалялась сборщиком мусора
    main.animation = QtCore.QPropertyAnimation(main.ui.area_menu, b"minimumWidth")
    main.animation.setDuration(250)
    main.animation.setStartValue(current_width)
    main.animation.setEndValue(new_width)
    main.animation.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
    main.animation.start()

