from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_TCAuth(object):
    def setupUi(self, TCAuth):
        TCAuth.setObjectName("TCAuth")
        TCAuth.resize(500, 590)
        TCAuth.setMinimumSize(QtCore.QSize(500, 590))
        TCAuth.setMaximumSize(QtCore.QSize(500, 590))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/white/icons 24px/white/white activity.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        TCAuth.setWindowIcon(icon)
        TCAuth.setStyleSheet("/* Default style */\n"
"* {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    background: none;\n"
"    padding: 0;\n"
"    margin: 0;\n"
"    color: #1b1e22;\n"
"    font: 9pt \"Segoe UI\";\n"
"}\n"
"\n"
"/* Background colors */\n"
"#centralwidget {\n"
"    background-color: #f5f5f5;\n"
"}\n"
"#top_cont,\n"
"#bot_cont {\n"
"    background-color: #ebebeb;\n"
"}\n"
"\n"
"/* Labels */\n"
"#top_title_cont QLabel {\n"
"    font: 63 10pt \"Segoe UI Semibold\";\n"
"}\n"
"\n"
"/* LineEdit */\n"
"QLineEdit {\n"
"    background-color: #ffffff;\n"
"    border-radius: 15px;\n"
"    border: 2px solid #dddddd;\n"
"     padding: 12px 20px;\n"
"}\n"
"QLineEdit::hover {\n"
"    border: 2px solid #55aaff;\n"
"}\n"
"\n"
"/* Buttons */\n"
"#top_btn_lang {\n"
"    text-align: left;\n"
"}\n"
"#reg_btn_createAcct,\n"
"#aut_btn_logIn {\n"
"    background-color: #ffffff;\n"
"    border-radius: 15px;\n"
"    border: 2px solid #dddddd;\n"
"     padding: 12px 20px;\n"
"}\n"
"#reg_btn_createAcct::hover,\n"
"#aut_btn_logIn::hover {\n"
"    border: 2px solid #55aaff;\n"
"    color: #55aaff;\n"
"}\n"
"#reg_btn_createAcct::pressed,\n"
"#aut_btn_logIn::pressed {\n"
"    background-color: #55aaff;\n"
"    border: 2px solid #55aaff;\n"
"    color: #1b1e22;\n"
"}\n"
"#aut_btn_createAcct {\n"
"    border-radius: 15px;\n"
"    border: 2px solid #dddddd;\n"
"     padding: 12px 20px;\n"
"}\n"
"#aut_btn_createAcct::hover {\n"
"    border: 2px solid #55aaff;\n"
"    color: #55aaff;\n"
"}\n"
"#aut_btn_createAcct::pressed {\n"
"    background-color: #55aaff;\n"
"    border: 2px solid #55aaff;\n"
"    color: #1b1e22;\n"
"}\n"
"#aut_btn_toggle_password,\n"
"#reg_btn_haveAcct {\n"
"    font: 63 9pt \"Segoe UI Semibold\";\n"
"    color: #55aaff;\n"
"}\n"
"#aut_btn_toggle_password::hover,\n"
"#reg_btn_haveAcct::hover {\n"
"    color: #4696ff;\n"
"}\n"
"#aut_btn_toggle_password::pressed,\n"
"#reg_btn_haveAcct:pressed {\n"
"    color: #3282ff;\n"
"}\n"
"\n"
"/* Icons for buttons */\n"
"#reg_btn_name_help,\n"
"#reg_btn_password_help {\n"
"    icon: url(:/dark/icons 24px/dark/dark help-circle.svg);\n"
"}\n"
"#reg_btn_name_help::hover,\n"
"#reg_btn_password_help::hover,\n"
"#reg_btn_name_help::pressed,\n"
"#reg_btn_password_help::pressed {\n"
"    icon: url(:/blue/icons 24px/blue/blue help-circle.svg);\n"
"}\n"
"#top_btn_lang {\n"
"    icon: url(:/dark/icons 24px/dark/dark globe.svg);\n"
"}\n"
"#top_btn_lang::hover,\n"
"#top_btn_lang::pressed {\n"
"    icon: url(:/blue/icons 24px/blue/blue globe.svg);\n"
"    color: #55aaff;\n"
"}\n"
"")
        TCAuth.setUnifiedTitleAndToolBarOnMac(False)
        self.centralwidget = QtWidgets.QWidget(TCAuth)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.body_cont = QtWidgets.QWidget(self.centralwidget)
        self.body_cont.setObjectName("body_cont")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.body_cont)
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.body_scont = QtWidgets.QWidget(self.body_cont)
        self.body_scont.setObjectName("body_scont")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.body_scont)
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3.setSpacing(15)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.top_cont = QtWidgets.QWidget(self.body_scont)
        self.top_cont.setObjectName("top_cont")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.top_cont)
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.top_scont = QtWidgets.QWidget(self.top_cont)
        self.top_scont.setObjectName("top_scont")
        self.verticalLayout_9 = QtWidgets.QVBoxLayout(self.top_scont)
        self.verticalLayout_9.setContentsMargins(15, 15, 15, 15)
        self.verticalLayout_9.setSpacing(15)
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.top_language_cont = QtWidgets.QWidget(self.top_scont)
        self.top_language_cont.setObjectName("top_language_cont")
        self.verticalLayout_8 = QtWidgets.QVBoxLayout(self.top_language_cont)
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.top_btn_lang = QtWidgets.QPushButton(self.top_language_cont)
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark globe.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.top_btn_lang.setIcon(icon1)
        self.top_btn_lang.setIconSize(QtCore.QSize(24, 24))
        self.top_btn_lang.setObjectName("top_btn_lang")
        self.verticalLayout_8.addWidget(self.top_btn_lang)
        self.verticalLayout_9.addWidget(self.top_language_cont, 0, QtCore.Qt.AlignRight)
        self.top_title_cont = QtWidgets.QWidget(self.top_scont)
        self.top_title_cont.setObjectName("top_title_cont")
        self.verticalLayout_7 = QtWidgets.QVBoxLayout(self.top_title_cont)
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_7.setSpacing(15)
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.top_lb_name = QtWidgets.QLabel(self.top_title_cont)
        self.top_lb_name.setAlignment(QtCore.Qt.AlignCenter)
        self.top_lb_name.setObjectName("top_lb_name")
        self.verticalLayout_7.addWidget(self.top_lb_name)
        self.top_lb_title = QtWidgets.QLabel(self.top_title_cont)
        self.top_lb_title.setAlignment(QtCore.Qt.AlignCenter)
        self.top_lb_title.setObjectName("top_lb_title")
        self.verticalLayout_7.addWidget(self.top_lb_title)
        self.verticalLayout_9.addWidget(self.top_title_cont, 0, QtCore.Qt.AlignHCenter)
        self.verticalLayout_4.addWidget(self.top_scont)
        self.verticalLayout_3.addWidget(self.top_cont, 0, QtCore.Qt.AlignTop)
        self.mid_cont = QtWidgets.QWidget(self.body_scont)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.mid_cont.sizePolicy().hasHeightForWidth())
        self.mid_cont.setSizePolicy(sizePolicy)
        self.mid_cont.setObjectName("mid_cont")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.mid_cont)
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 15)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.mid_scont = QtWidgets.QWidget(self.mid_cont)
        self.mid_scont.setObjectName("mid_scont")
        self.verticalLayout_11 = QtWidgets.QVBoxLayout(self.mid_scont)
        self.verticalLayout_11.setContentsMargins(15, 15, 15, 15)
        self.verticalLayout_11.setSpacing(15)
        self.verticalLayout_11.setObjectName("verticalLayout_11")
        self.mid_sscont = QtWidgets.QWidget(self.mid_scont)
        self.mid_sscont.setObjectName("mid_sscont")
        self.verticalLayout_12 = QtWidgets.QVBoxLayout(self.mid_sscont)
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName("verticalLayout_12")
        self.mid_swget = QtWidgets.QStackedWidget(self.mid_sscont)
        self.mid_swget.setObjectName("mid_swget")
        self.authorization_page = QtWidgets.QWidget()
        self.authorization_page.setObjectName("authorization_page")
        self.verticalLayout_14 = QtWidgets.QVBoxLayout(self.authorization_page)
        self.verticalLayout_14.setContentsMargins(30, 0, 30, 0)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName("verticalLayout_14")
        self.authorization_cont = QtWidgets.QWidget(self.authorization_page)
        self.authorization_cont.setObjectName("authorization_cont")
        self.verticalLayout_15 = QtWidgets.QVBoxLayout(self.authorization_cont)
        self.verticalLayout_15.setContentsMargins(0, 5, 0, 5)
        self.verticalLayout_15.setSpacing(15)
        self.verticalLayout_15.setObjectName("verticalLayout_15")
        self.aut_name_cont = QtWidgets.QWidget(self.authorization_cont)
        self.aut_name_cont.setObjectName("aut_name_cont")
        self.verticalLayout_18 = QtWidgets.QVBoxLayout(self.aut_name_cont)
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_18.setSpacing(5)
        self.verticalLayout_18.setObjectName("verticalLayout_18")
        self.aut_lb_name = QtWidgets.QLabel(self.aut_name_cont)
        self.aut_lb_name.setObjectName("aut_lb_name")
        self.verticalLayout_18.addWidget(self.aut_lb_name)
        self.aut_le_name = QtWidgets.QLineEdit(self.aut_name_cont)
        self.aut_le_name.setInputMethodHints(QtCore.Qt.ImhNone)
        self.aut_le_name.setMaxLength(25)
        self.aut_le_name.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.aut_le_name.setDragEnabled(False)
        self.aut_le_name.setObjectName("aut_le_name")
        self.verticalLayout_18.addWidget(self.aut_le_name)
        self.verticalLayout_15.addWidget(self.aut_name_cont, 0, QtCore.Qt.AlignTop)
        self.aut_password_cont = QtWidgets.QWidget(self.authorization_cont)
        self.aut_password_cont.setObjectName("aut_password_cont")
        self.verticalLayout_17 = QtWidgets.QVBoxLayout(self.aut_password_cont)
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_17.setSpacing(5)
        self.verticalLayout_17.setObjectName("verticalLayout_17")
        self.aut_lb_password = QtWidgets.QLabel(self.aut_password_cont)
        self.aut_lb_password.setObjectName("aut_lb_password")
        self.verticalLayout_17.addWidget(self.aut_lb_password)
        self.aut_le_password = QtWidgets.QLineEdit(self.aut_password_cont)
        self.aut_le_password.setMaxLength(25)
        self.aut_le_password.setEchoMode(QtWidgets.QLineEdit.Password)
        self.aut_le_password.setObjectName("aut_le_password")
        self.verticalLayout_17.addWidget(self.aut_le_password)
        self.aut_btn_toggle_password = QtWidgets.QPushButton(self.aut_password_cont)
        self.aut_btn_toggle_password.setObjectName("aut_btn_toggle_password")
        self.verticalLayout_17.addWidget(self.aut_btn_toggle_password, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_15.addWidget(self.aut_password_cont, 0, QtCore.Qt.AlignTop)
        self.aut_operation_cont = QtWidgets.QWidget(self.authorization_cont)
        self.aut_operation_cont.setObjectName("aut_operation_cont")
        self.verticalLayout_19 = QtWidgets.QVBoxLayout(self.aut_operation_cont)
        self.verticalLayout_19.setContentsMargins(0, 0, 0, 5)
        self.verticalLayout_19.setSpacing(15)
        self.verticalLayout_19.setObjectName("verticalLayout_19")
        self.aut_btn_logIn = QtWidgets.QPushButton(self.aut_operation_cont)
        self.aut_btn_logIn.setObjectName("aut_btn_logIn")
        self.verticalLayout_19.addWidget(self.aut_btn_logIn)
        self.aut_btn_createAcct = QtWidgets.QPushButton(self.aut_operation_cont)
        self.aut_btn_createAcct.setObjectName("aut_btn_createAcct")
        self.verticalLayout_19.addWidget(self.aut_btn_createAcct)
        self.verticalLayout_15.addWidget(self.aut_operation_cont, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_14.addWidget(self.authorization_cont, 0, QtCore.Qt.AlignTop)
        self.mid_swget.addWidget(self.authorization_page)
        self.registration_page = QtWidgets.QWidget()
        self.registration_page.setObjectName("registration_page")
        self.verticalLayout_13 = QtWidgets.QVBoxLayout(self.registration_page)
        self.verticalLayout_13.setContentsMargins(30, 0, 30, 0)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName("verticalLayout_13")
        self.registration_cont = QtWidgets.QWidget(self.registration_page)
        self.registration_cont.setObjectName("registration_cont")
        self.verticalLayout_16 = QtWidgets.QVBoxLayout(self.registration_cont)
        self.verticalLayout_16.setContentsMargins(0, 5, 0, 5)
        self.verticalLayout_16.setSpacing(15)
        self.verticalLayout_16.setObjectName("verticalLayout_16")
        self.reg_name_cont = QtWidgets.QWidget(self.registration_cont)
        self.reg_name_cont.setObjectName("reg_name_cont")
        self.verticalLayout_21 = QtWidgets.QVBoxLayout(self.reg_name_cont)
        self.verticalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_21.setSpacing(5)
        self.verticalLayout_21.setObjectName("verticalLayout_21")
        self.reg_name_title = QtWidgets.QWidget(self.reg_name_cont)
        self.reg_name_title.setObjectName("reg_name_title")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.reg_name_title)
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.reg_lb_name = QtWidgets.QLabel(self.reg_name_title)
        self.reg_lb_name.setObjectName("reg_lb_name")
        self.horizontalLayout_2.addWidget(self.reg_lb_name)
        self.reg_btn_name_help = QtWidgets.QPushButton(self.reg_name_title)
        self.reg_btn_name_help.setText("")
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark help-circle.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.reg_btn_name_help.setIcon(icon2)
        self.reg_btn_name_help.setIconSize(QtCore.QSize(20, 20))
        self.reg_btn_name_help.setObjectName("reg_btn_name_help")
        self.horizontalLayout_2.addWidget(self.reg_btn_name_help, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_21.addWidget(self.reg_name_title, 0, QtCore.Qt.AlignBottom)
        self.reg_le_name = QtWidgets.QLineEdit(self.reg_name_cont)
        self.reg_le_name.setMaxLength(25)
        self.reg_le_name.setObjectName("reg_le_name")
        self.verticalLayout_21.addWidget(self.reg_le_name)
        self.verticalLayout_16.addWidget(self.reg_name_cont, 0, QtCore.Qt.AlignTop)
        self.reg_password_cont = QtWidgets.QWidget(self.registration_cont)
        self.reg_password_cont.setObjectName("reg_password_cont")
        self.verticalLayout_20 = QtWidgets.QVBoxLayout(self.reg_password_cont)
        self.verticalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_20.setSpacing(4)
        self.verticalLayout_20.setObjectName("verticalLayout_20")
        self.reg_password_title = QtWidgets.QWidget(self.reg_password_cont)
        self.reg_password_title.setObjectName("reg_password_title")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.reg_password_title)
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.reg_lb_password = QtWidgets.QLabel(self.reg_password_title)
        self.reg_lb_password.setObjectName("reg_lb_password")
        self.horizontalLayout.addWidget(self.reg_lb_password)
        self.reg_btn_password_help = QtWidgets.QPushButton(self.reg_password_title)
        self.reg_btn_password_help.setText("")
        self.reg_btn_password_help.setIcon(icon2)
        self.reg_btn_password_help.setIconSize(QtCore.QSize(20, 20))
        self.reg_btn_password_help.setObjectName("reg_btn_password_help")
        self.horizontalLayout.addWidget(self.reg_btn_password_help, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_20.addWidget(self.reg_password_title, 0, QtCore.Qt.AlignBottom)
        self.reg_le_password = QtWidgets.QLineEdit(self.reg_password_cont)
        self.reg_le_password.setMaxLength(25)
        self.reg_le_password.setEchoMode(QtWidgets.QLineEdit.Password)
        self.reg_le_password.setObjectName("reg_le_password")
        self.verticalLayout_20.addWidget(self.reg_le_password)
        self.verticalLayout_16.addWidget(self.reg_password_cont, 0, QtCore.Qt.AlignTop)
        self.reg_operation_cont = QtWidgets.QWidget(self.registration_cont)
        self.reg_operation_cont.setObjectName("reg_operation_cont")
        self.verticalLayout_22 = QtWidgets.QVBoxLayout(self.reg_operation_cont)
        self.verticalLayout_22.setContentsMargins(0, 0, 0, 5)
        self.verticalLayout_22.setSpacing(15)
        self.verticalLayout_22.setObjectName("verticalLayout_22")
        self.reg_btn_createAcct = QtWidgets.QPushButton(self.reg_operation_cont)
        self.reg_btn_createAcct.setObjectName("reg_btn_createAcct")
        self.verticalLayout_22.addWidget(self.reg_btn_createAcct)
        self.reg_btn_haveAcct = QtWidgets.QPushButton(self.reg_operation_cont)
        self.reg_btn_haveAcct.setObjectName("reg_btn_haveAcct")
        self.verticalLayout_22.addWidget(self.reg_btn_haveAcct)
        self.verticalLayout_16.addWidget(self.reg_operation_cont, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_13.addWidget(self.registration_cont, 0, QtCore.Qt.AlignTop)
        self.mid_swget.addWidget(self.registration_page)
        self.verticalLayout_12.addWidget(self.mid_swget)
        self.verticalLayout_11.addWidget(self.mid_sscont)
        self.verticalLayout_5.addWidget(self.mid_scont)
        self.verticalLayout_3.addWidget(self.mid_cont)
        self.bot_cont = QtWidgets.QWidget(self.body_scont)
        self.bot_cont.setObjectName("bot_cont")
        self.verticalLayout_6 = QtWidgets.QVBoxLayout(self.bot_cont)
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.bot_scont = QtWidgets.QWidget(self.bot_cont)
        self.bot_scont.setObjectName("bot_scont")
        self.verticalLayout_10 = QtWidgets.QVBoxLayout(self.bot_scont)
        self.verticalLayout_10.setContentsMargins(15, 15, 15, 15)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName("verticalLayout_10")
        self.bot_lb_company = QtWidgets.QLabel(self.bot_scont)
        self.bot_lb_company.setAlignment(QtCore.Qt.AlignCenter)
        self.bot_lb_company.setObjectName("bot_lb_company")
        self.verticalLayout_10.addWidget(self.bot_lb_company)
        self.verticalLayout_6.addWidget(self.bot_scont, 0, QtCore.Qt.AlignHCenter)
        self.verticalLayout_3.addWidget(self.bot_cont, 0, QtCore.Qt.AlignBottom)
        self.verticalLayout_2.addWidget(self.body_scont)
        self.verticalLayout.addWidget(self.body_cont)
        TCAuth.setCentralWidget(self.centralwidget)

        self.retranslateUi(TCAuth)
        self.mid_swget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(TCAuth)

    def retranslateUi(self, TCAuth):
        _translate = QtCore.QCoreApplication.translate
        TCAuth.setWindowTitle(_translate("TCAuth", "Automated system «TestСase»"))
        self.top_btn_lang.setText(_translate("TCAuth", "Russian"))
        self.top_lb_name.setText(_translate("TCAuth", "Automated system «TestСase»"))
        self.top_lb_title.setText(_translate("TCAuth", "Authentication"))
        self.aut_lb_name.setText(_translate("TCAuth", "Enter the account name"))
        self.aut_le_name.setPlaceholderText(_translate("TCAuth", "Name"))
        self.aut_lb_password.setText(_translate("TCAuth", "Enter the account password"))
        self.aut_le_password.setPlaceholderText(_translate("TCAuth", "Password"))
        self.aut_btn_toggle_password.setText(_translate("TCAuth", "Show password"))
        self.aut_btn_logIn.setText(_translate("TCAuth", "Log in"))
        self.aut_btn_createAcct.setText(_translate("TCAuth", "Create an account"))
        self.reg_lb_name.setText(_translate("TCAuth", "Enter the account name"))
        self.reg_le_name.setPlaceholderText(_translate("TCAuth", "Name"))
        self.reg_lb_password.setText(_translate("TCAuth", "Enter the account password"))
        self.reg_le_password.setPlaceholderText(_translate("TCAuth", "Password"))
        self.reg_btn_createAcct.setText(_translate("TCAuth", "Create an account"))
        self.reg_btn_haveAcct.setText(_translate("TCAuth", "I have an account"))
        self.bot_lb_company.setText(_translate("TCAuth", "©️ Dmitriev Corporation, 2025"))
import resources.tc_resources


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    TCAuth = QtWidgets.QMainWindow()
    ui = Ui_TCAuth()
    ui.setupUi(TCAuth)
    TCAuth.show()
    sys.exit(app.exec_())
