from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_TCMain(object):
    def setupUi(self, TCMain):
        TCMain.setObjectName("TCMain")
        TCMain.resize(900, 650)
        TCMain.setMinimumSize(QtCore.QSize(900, 650))
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/white/icons 24px/white/white activity.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        TCMain.setWindowIcon(icon)
        TCMain.setStyleSheet("/* Default style */\n"
"* {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    background: none;\n"
"    padding: 0;\n"
"    margin: 0;\n"
"    color: #1b1e22;\n"
"    font: 9pt \"Segoe UI\";\n"
"}\n"
"#lb_as2_prf_name, #lb_as2_prf_ID {\n"
"    font: 63 9pt \"Segoe UI Semibold\";\n"
"}\n"
"\n"
"#lb_gr_select_group,\n"
"#lb_tc_select_group {\n"
"    color: #55aaff;\n"
"    font: 63 9pt \"Segoe UI Semibold\";\n"
"}\n"
"\n"
"/* Background colors */\n"
"#centralwidget {\n"
"    background-color: #f5f5f5;\n"
"}\n"
"#area_menu {\n"
"    background-color: #eaeaea;\n"
"}\n"
"#body_header_container, \n"
"#body_footer_container,\n"
"#area_aside1, \n"
"#swget_aside1 {\n"
"    background-color: #ebebeb;\n"
"}\n"
"#body_reference_container,\n"
"#area_aside2, \n"
"#swget_aside2 {\n"
"    background-color: #f0f0f0;\n"
"}\n"
"\n"
"\n"
"\n"
"/* Main Menu & Header & Reference */\n"
"/* > Buttons — Main */\n"
"#menu_btnGroup_top_container  QPushButton,\n"
"#menu_btnGroup_mid_container  QPushButton {\n"
"    text-align: left;\n"
"    padding: 12px 30px;\n"
"    border-top-left-radius: 10px;\n"
"    border-bottom-left-radius: 10px;\n"
"}\n"
"#menu_btnGroup_top_container  QPushButton::hover,\n"
"#menu_btnGroup_mid_container  QPushButton::hover {\n"
"    background-color: #ffffff;\n"
"    border-right: 6px solid #55aaff;\n"
"}\n"
"\n"
"/* > Buttons — Header */\n"
"#body_header_container QPushButton {\n"
"    padding: 7px 7px;\n"
"    border-radius: 10px;\n"
"}\n"
"#body_header_container QPushButton::hover {\n"
"    background-color: #ffffff;\n"
"}\n"
"#area_menu QPushButton::pressed, \n"
"#body_header_container QPushButton::pressed {\n"
"    background-color: #55aaff;\n"
"}\n"
"#btn_ref_manual, \n"
"#btn_cm_manual {\n"
"    font: 63 9pt \"Segoe UI Semibold\";\n"
"    color: #55aaff;\n"
"}\n"
"#btn_ref_manual::hover, \n"
"#btn_cm_manual::hover {\n"
"    color: #4696ff;\n"
"}\n"
"#btn_ref_manual::pressed, \n"
"#btn_cm_manual::pressed {\n"
"    color: #3282ff;\n"
"}\n"
"\n"
"\n"
"\n"
"/* Aside1 */\n"
"/* Aside1 - All Styles & Buttons */\n"
"#body_content_aside1_top_container, \n"
"#body_content_aside1_bot_container {\n"
"    border-top: 2px solid #f0f0f0;\n"
"    border-bottom: 2px solid #f0f0f0;\n"
"}\n"
"#body_content_aside1_bot_container QPushButton {\n"
"    background-color: #eaeaea;\n"
"    text-align: left;\n"
"    padding: 12px 30px;\n"
"    border-radius: 10px;\n"
"}\n"
"#btn_as1_apply::hover {\n"
"    border-bottom-left-radius: 0;\n"
"    border-bottom-right-radius: 0;\n"
"    background-color: #ffffff;\n"
"    border-bottom: 6px solid #88da65;\n"
"}\n"
"#btn_as1_cancel::hover {\n"
"    border-bottom-left-radius: 0;\n"
"    border-bottom-right-radius: 0;\n"
"    background-color: #ffffff;\n"
"    border-bottom: 6px solid #f55144;\n"
"}\n"
"#btn_as1_apply::pressed {\n"
"    background-color: #88da65;\n"
"}\n"
"#btn_as1_cancel::pressed {\n"
"    background-color: #f55144;\n"
"}\n"
"\n"
"/* > Page — Create & Edit Groups || Create & Edit Testcases */\n"
"#lb_as1_gr_name,\n"
"#bc_aside1_testcase_content QPlainTextEdit {\n"
"    background-color: #ffffff;\n"
"    border-radius: 15px;\n"
"    border: 2px solid #dddddd; \n"
"     padding: 12px 20px;\n"
"}\n"
"#lb_as1_gr_name::hover,\n"
"#bc_aside1_testcase_content QPlainTextEdit::hover {\n"
"    border: 2px solid #55aaff;\n"
"    color: #55aaff;\n"
"}\n"
"#lb_as1_gr_name::pressed,\n"
"#bc_aside1_testcase_content QPlainTextEdit::pressed {\n"
"    border: 2px solid #55aaff; \n"
"}\n"
"\n"
"/* > Page - Admin: Account, New Admin */\n"
"#bc_aside1_apanel_container QLineEdit,\n"
"#bc_aside1_profile_mid_container QLineEdit {\n"
"    background-color: #ffffff;\n"
"    border-radius: 15px;\n"
"    border: 2px solid #dddddd; \n"
"     padding: 12px 20px;\n"
"}\n"
"#bc_aside1_apanel_container QLineEdit::hover,\n"
"#bc_aside1_profile_mid_container QLineEdit::hover {\n"
"    border: 2px solid #55aaff;\n"
"    color: #55aaff;\n"
"}\n"
"#bc_aside1_apanel_container QLineEdit::pressed,\n"
"#bc_aside1_profile_mid_container QLineEdit::pressed {\n"
"    border: 2px solid #55aaff; \n"
"}\n"
"\n"
"\n"
"\n"
"/* Aside2 */\n"
"/* Aside2 - All Styles & Buttons */\n"
"#body_content_aside2_top_container {\n"
"    border-top: 2px solid #eaeaea;\n"
"    border-bottom: 2px solid #eaeaea;\n"
"}\n"
"\n"
"/* > Page — Admin panel */\n"
"#bc_aside2_apanel_top_container QPushButton {\n"
"    background-color: #eaeaea;\n"
"    text-align: left;\n"
"    padding: 12px 30px;\n"
"    border-radius: 10px;\n"
"}\n"
"#bc_aside2_apanel_top_container QPushButton::hover {\n"
"    border-bottom-left-radius: 0;\n"
"    border-bottom-right-radius: 0;\n"
"    background-color: #ffffff;\n"
"    border-bottom: 6px solid #55aaff;\n"
"}\n"
"#bc_aside2_apanel_top_container QPushButton::pressed {\n"
"    background-color: #55aaff;\n"
"}\n"
"\n"
"/* > Page — Profile */\n"
"#bc_aside2_profile_bot_container QPushButton {\n"
"    background-color: #eaeaea;\n"
"    text-align: left;\n"
"    padding: 12px 30px;\n"
"    border-radius: 10px;\n"
"}\n"
"#bc_aside2_profile_bot_container QPushButton::hover {\n"
"    border-bottom-left-radius: 0;\n"
"    border-bottom-right-radius: 0;\n"
"    background-color: #ffffff;\n"
"    border-bottom: 6px solid #55aaff;\n"
"}\n"
"#bc_aside2_profile_bot_container QPushButton::pressed {\n"
"    background-color: #55aaff;\n"
"}\n"
"\n"
"/* > Page — Reference */\n"
"#bc_aside2_reference_top_container QPushButton {\n"
"    background-color: #eaeaea;\n"
"    text-align: left;\n"
"    padding: 12px 30px;\n"
"    border-radius: 10px;\n"
"}\n"
"#bc_aside2_reference_top_container QPushButton::hover {\n"
"    border-bottom-left-radius: 0;\n"
"    border-bottom-right-radius: 0;\n"
"    background-color: #ffffff;\n"
"    border-bottom: 6px solid #55aaff;\n"
"}\n"
"#bc_aside2_reference_top_container QPushButton::pressed {\n"
"    background-color: #55aaff;\n"
"}\n"
"\n"
"/* > Page — Settings */\n"
"#bc_aside2_settings_top_container QPushButton {\n"
"    text-align: left;\n"
"    padding: 7px 7px;\n"
"    border-radius: 10px;\n"
"}\n"
"#bc_aside2_settings_top_container QPushButton::hover {\n"
"      font: 63 9pt \"Segoe UI Semibold\";\n"
"    color: #55aaff;\n"
"}\n"
"#bc_aside2_settings_top_container QPushButton::pressed {\n"
"      font: 63 9pt \"Segoe UI Semibold\";\n"
"    color: #ffffff;\n"
"    background-color: #55aaff;\n"
"}\n"
"\n"
"/* > Page — View Testcases */\n"
"#lb_as2_vtc_target_text, \n"
"#lb_as2_vtc_precondition_text, \n"
"#lb_as2_vtc_steps_text,\n"
"#lb_as2_vtc_expRes_text, \n"
"#lb_as2_vtc_actRes_text, \n"
"#lb_as2_vtc_status_text {\n"
"    background-color: #ffffff;\n"
"    border-radius: 15px;\n"
"    border: 2px solid #dddddd; \n"
"     padding: 10px 10px;\n"
"}\n"
"#lb_as2_vtc_target_text::hover, \n"
"#lb_as2_vtc_precondition_text::hover, \n"
"#lb_as2_vtc_steps_text::hover,\n"
"#lb_as2_vtc_expRes_text::hover, \n"
"#lb_as2_vtc_actRes_text::hover, \n"
"#lb_as2_vtc_status_text::hover {\n"
"    border: 2px solid #55aaff;\n"
"    color: #55aaff;\n"
"}\n"
"#lb_as2_vtc_target_text::pressed, \n"
"#lb_as2_vtc_precondition_text::pressed, \n"
"#lb_as2_vtc_steps_text::pressed,\n"
"#lb_as2_vtc_expRes_text::pressed, \n"
"#lb_as2_vtc_actRes_text::pressed, \n"
"#lb_as2_vtc_status_text::pressed {\n"
"    border: 2px solid #55aaff; \n"
"}\n"
"\n"
"\n"
"\n"
"/* Pages */\n"
"/* Pages - All Border */\n"
"#body_content_main_subContainer {\n"
"    border: 1px solid #eaeaea;\n"
"}\n"
"/* Pages - Control Panel */\n"
"#bc_main_groups_main_cpanel,\n"
"#bc_main_testcase_main_cpanel {\n"
"    background-color: #ebebeb;\n"
"    border-radius: 10px;\n"
"}\n"
"#bc_main_groups_main_cpanel QPushButton,\n"
"#bc_main_testcase_main_cpanel QPushButton {\n"
"    padding: 7px 7px;\n"
"    border-radius: 10px;\n"
"}\n"
"#bc_main_groups_main_cpanel QPushButton::hover,\n"
"#bc_main_testcase_main_cpanel QPushButton::hover {\n"
"    background-color: #ffffff;\n"
"}\n"
"#bc_main_groups_main_cpanel QPushButton::pressed,\n"
"#bc_main_testcase_main_cpanel QPushButton::pressed {\n"
"    background-color: #55aaff;\n"
"}\n"
"\n"
"/* Page — Home */\n"
"#lb_hm_title {\n"
"    font: 63 48pt \"Segoe UI Semibold\";\n"
"}\n"
"#bc_main_home_section1_title, \n"
"#bc_main_home_section2_title {\n"
"    background-color: #eaeaea;\n"
"    border-radius: 15px;\n"
"}\n"
"\n"
"/* Page — Group */\n"
"#lb_gr_title {\n"
"    font: 63 36pt \"Segoe UI Semibold\";\n"
"}\n"
"\n"
"/* Page — Testcase */\n"
"#lb_tc_title {\n"
"    font: 63 24pt \"Segoe UI Semibold\";\n"
"}\n"
"#lb_tc_name {\n"
"    font: 63 16pt \"Segoe UI Semibold\";\n"
"}\n"
"\n"
"/* Page — Algorithm */\n"
"#lb_al_title {\n"
"    font: 63 24pt \"Segoe UI Semibold\";\n"
"}\n"
"#bc_main_algorithm_bot_subContainer QPushButton {\n"
"    background-color: #eaeaea;\n"
"    text-align: left;\n"
"    padding: 12px 30px;\n"
"    border-radius: 10px;\n"
"}\n"
"#bc_main_algorithm_bot_subContainer QPushButton::hover {\n"
"    border-bottom-left-radius: 0;\n"
"    border-bottom-right-radius: 0;\n"
"    background-color: #ffffff;\n"
"    border-bottom: 6px solid #55aaff;\n"
"}\n"
"#bc_main_algorithm_bot_subContainer QPushButton::pressed {\n"
"    background-color: #55aaff;\n"
"}\n"
"#bc_main_algorithm_mid_subContainer QPlainTextEdit {\n"
"    background-color: #ffffff;\n"
"    border-radius: 15px;\n"
"    border: 2px solid #dddddd; \n"
"     padding: 10px 10px;\n"
"}\n"
"#bc_main_algorithm_mid_subContainer QPlainTextEdit::hover,\n"
"#bc_main_algorithm_mid_subContainer QPlainTextEdit::pressed {\n"
"    border: 2px solid #55aaff;\n"
"}\n"
"\n"
"\n"
"\n"
"/* Others - ScrollArea, ComboBoox */\n"
"/* > ScrollArea - Main & Aside1 & Aside2 */\n"
"QScrollArea {\n"
"    background-color: transparent;\n"
"}\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #ebebeb;\n"
"    width: 10px;\n"
"    margin: 21px 0 21px 0;\n"
"    border-radius: 0px;\n"
"}\n"
"QScrollBar::handle:vertical {\n"
"    background: #bbddff;\n"
"    min-height: 25px;\n"
"    border-radius: 5px;\n"
"}\n"
"QScrollBar::add-line:vertical,\n"
"QScrollBar::sub-line:vertical {\n"
"    border: none;\n"
"    background: #eaeaea;\n"
"    height: 20px;\n"
"    border-top-left-radius: 5px;\n"
"    border-top-right-radius: 5px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::add-line:vertical {\n"
"    subcontrol-position: bottom;\n"
"}\n"
"QScrollBar::sub-line:vertical {\n"
"    subcontrol-position: top;\n"
"}\n"
"QScrollBar::up-arrow:vertical, \n"
"QScrollBar::down-arrow:vertical,\n"
"QScrollBar::add-page:vertical, \n"
"QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"#tc_mid QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #f0f0f0;\n"
"    width: 10px;\n"
"    margin: 21px 0 21px 0;\n"
"    border-radius: 0px;\n"
"}\n"
"#tc_mid QScrollBar::add-line:vertical,\n"
"#tc_mid QScrollBar::sub-line:vertical {\n"
"    border: none;\n"
"    background: #f0f0f0;\n"
"    height: 20px;\n"
"    border-top-left-radius: 5px;\n"
"    border-top-right-radius: 5px;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"\n"
"/* > ComboBox */\n"
"QComboBox {\n"
"    padding: 5px 15px;\n"
"    border: 1.6px solid #dddddd;\n"
"    border-radius: 10px;\n"
"    background-color: transparent;\n"
"}\n"
"QComboBox:hover {\n"
"    border: 1.6px solid #55aaff;\n"
"}\n"
"QComboBox::drop-down {\n"
"    subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 35px;\n"
"    border-left-width: 3px;\n"
"    border-left-color: #dddddd;\n"
"    border-left-style: solid;\n"
"    border-top-right-radius: 3px;\n"
"    border-bottom-right-radius: 3px;\n"
"    background-image: url(:/dark/icons 24px/dark/dark chevron-down.svg);\n"
"    background-position: center;\n"
"    background-repeat: no-reperat;    \n"
"}\n"
"QComboBox QAbstractItemView {\n"
"    padding: 5px 10px;\n"
"    border-radius: 5px;\n"
"    background-color: #f0f0f0;\n"
"    selection-background-color: #55aaff;\n"
"}\n"
"\n"
"/* > QCheckBox - Accounts */\n"
"#bc_aside1_saveAlgorithm_content QCheckBox {\n"
"    spacing: 10px;\n"
"}\n"
"\n"
"/* Buttons - Change Icons for Hover & Pressed */\n"
"\n"
"/* > QCheckBox - Accounts*/\n"
"#bc_aside1_saveAlgorithm_content QCheckBox::indicator:unchecked {\n"
"    image: url(:/dark/icons 24px/dark/dark square.svg);\n"
"}\n"
"#bc_aside1_saveAlgorithm_content QCheckBox::indicator:checked {\n"
"    image: url(:/dark/icons 24px/dark/dark check-square.svg);\n"
"}\n"
"#bc_aside1_saveAlgorithm_content QCheckBox::indicator:unchecked:hover {\n"
"    image: url(:/blue/icons 24px/blue/blue square.svg);\n"
"}\n"
"#bc_aside1_saveAlgorithm_content QCheckBox::indicator:checked:hover {\n"
"    image: url(:/blue/icons 24px/blue/blue check-square.svg);\n"
"}\n"
"\n"
"/* > QCheckBox - Theme */\n"
"#cbox_as2_stg_theme::indicator:unchecked {\n"
"    image: url(:/dark/icons 24px/dark/dark sun.svg);\n"
"}\n"
"#cbox_as2_stg_theme::indicator:checked {\n"
"    image: url(:/dark/icons 24px/dark/dark moon.svg);\n"
"}\n"
"#cbox_as2_stg_theme::indicator:unchecked::hover {\n"
"    image: url(:/others/icons 24px/others/sun.svg);\n"
"}\n"
"#cbox_as2_stg_theme::indicator:checked::hover {\n"
"    image: url(:/others/icons 24px/others/moon.svg);\n"
"}\n"
"\n"
"\n"
"/* > Icons for all buttons */\n"
"#btn_mn_menu {\n"
"    icon: url(:/dark/icons 24px/dark/dark menu.svg);\n"
"}\n"
"#btn_mn_home {\n"
"    icon: url(:/dark/icons 24px/dark/dark home.svg);\n"
"}\n"
"#btn_mn_group {\n"
"    icon: url(:/dark/icons 24px/dark/dark folder.svg);\n"
"}\n"
"#btn_mn_fave {\n"
"    icon: url(:/dark/icons 24px/dark/dark bookmark.svg);\n"
"}\n"
"#btn_mn_algo {\n"
"    icon: url(:/dark/icons 24px/dark/dark code.svg);\n"
"}\n"
"\n"
"#btn_hdr_apanel {\n"
"    icon: url(:/dark/icons 24px/dark/dark trello.svg);\n"
"}\n"
"#btn_hdr_profile {\n"
"    icon: url(:/dark/icons 24px/dark/dark user.svg);\n"
"}\n"
"#btn_hdr_ref {\n"
"    icon: url(:/dark/icons 24px/dark/dark info.svg);\n"
"}\n"
"#btn_hdr_settigns {\n"
"    icon: url(:/dark/icons 24px/dark/dark settings.svg);\n"
"}\n"
"\n"
"#btn_gr_cp_fave {\n"
"    icon: url(:/dark/icons 24px/dark/dark star.svg);\n"
"}\n"
"#btn_gr_cp_open,\n"
"#btn_tc_cp_open,\n"
"#btn_as2_vtc_actRes_image {\n"
"    icon: url(:/dark/icons 24px/dark/dark external-link.svg);\n"
"}\n"
"#btn_gr_cp_save {\n"
"    icon: url(:/dark/icons 24px/dark/dark save.svg);\n"
"}\n"
"#btn_gr_cp_add,\n"
"#btn_tc_cp_add {\n"
"    icon: url(:/dark/icons 24px/dark/dark plus.svg);\n"
"}\n"
"#btn_gr_cp_edit,\n"
"#btn_tc_cp_edit {\n"
"    icon: url(:/dark/icons 24px/dark/dark edit.svg);\n"
"}\n"
"#btn_gr_cp_delete,\n"
"#btn_tc_cp_delete {\n"
"    icon: url(:/dark/icons 24px/dark/dark trash-2.svg);\n"
"}\n"
"\n"
"#btn_al_analyze {\n"
"    icon: url(:/dark/icons 24px/dark/dark play.svg);\n"
"}\n"
"#btn_al_clear {\n"
"    icon: url(:/dark/icons 24px/dark/dark delete.svg);\n"
"}\n"
"#btn_al_save {\n"
"    icon: url(:/dark/icons 24px/dark/dark save.svg);\n"
"}\n"
"#btn_al_history {\n"
"    icon: url(:/dark/icons 24px/dark/dark upload.svg);\n"
"}\n"
"\n"
"#btn_as1_apply {\n"
"    icon: url(:/dark/icons 24px/dark/dark check.svg);\n"
"}\n"
"#btn_as1_cancel,\n"
"#btn_as1_close,\n"
"#btn_as2_close,\n"
"#btn_as1_tc_actRes_close {\n"
"    icon: url(:/dark/icons 24px/dark/dark x.svg);\n"
"}\n"
"#btn_as1_tc_actRes_image {\n"
"    icon: url(:/dark/icons 24px/dark/dark image.svg);\n"
"}\n"
"\n"
"#btn_as2_prf_changePass {\n"
"    icon: url(:/dark/icons 24px/dark/dark unlock.svg);\n"
"}\n"
"#btn_as2_prf_logOut {\n"
"    icon: url(:/dark/icons 24px/dark/dark log-out.svg);\n"
"}\n"
"\n"
"#btn_as2_ref_manual {\n"
"    icon: url(:/dark/icons 24px/dark/dark book.svg);\n"
"}\n"
"#btn_as2_ref_program {\n"
"    icon: url(:/dark/icons 24px/dark/dark help-circle.svg);\n"
"}\n"
"#btn_as2_ref_author {\n"
"    icon: url(:/dark/icons 24px/dark/dark github.svg);\n"
"}\n"
"\n"
"#btn_as2_ap_appAdmin {\n"
"    icon: url(:/dark/icons 24px/dark/dark user-check.svg);\n"
"}\n"
"#btn_as2_ap_createAccount {\n"
"    icon: url(:/dark/icons 24px/dark/dark user-plus.svg);\n"
"}\n"
"#btn_as2_ap_rmFaveGroups {\n"
"    icon: url(:/dark/icons 24px/dark/dark star.svg);\n"
"}\n"
"\n"
"\n"
"/* > QPushButton - Aside1 & Aside2 (X) - Images & (X) */\n"
"#btn_as1_close::hover, \n"
"#btn_as2_close::hover,\n"
"#btn_as1_tc_actRes_close::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue x.svg);\n"
"}\n"
"#btn_as1_close::pressed, \n"
"#btn_as2_close::pressed,\n"
"#btn_as1_tc_actRes_close::pressed {\n"
"    icon: url(:/white/icons 24px/white/white x.svg);\n"
"}\n"
"\n"
"/* > QPushButton - Header */\n"
"#btn_hdr_apanel::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue trello.svg);\n"
"}\n"
"#btn_hdr_profile::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue user.svg);\n"
"}\n"
"#btn_hdr_ref::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue info.svg);\n"
"}\n"
"#btn_hdr_settigns::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue settings.svg);\n"
"}\n"
"\n"
"#btn_hdr_apanel::pressed {\n"
"    icon: url(:/white/icons 24px/white/white trello.svg);\n"
"}\n"
"#btn_hdr_profile::pressed {\n"
"    icon: url(:/white/icons 24px/white/white user.svg);\n"
"}\n"
"#btn_hdr_ref::pressed {\n"
"    icon: url(:/white/icons 24px/white/white info.svg);\n"
"}\n"
"#btn_hdr_settigns::pressed {\n"
"    icon: url(:/white/icons 24px/white/white settings.svg);\n"
"}\n"
"\n"
"/* > QPushButton - Menu */\n"
"#btn_mn_menu::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue menu.svg);\n"
"}\n"
"#btn_mn_menu::pressed {\n"
"    icon: url(:/white/icons 24px/white/white menu.svg);\n"
"}\n"
"\n"
"/* > QPushButton - Control Panel for Groups & TestCases - Images & (X) */\n"
"#btn_gr_cp_fave::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue star.svg);\n"
"}\n"
"#btn_gr_cp_open::hover,\n"
"#btn_tc_cp_open::hover,\n"
"#btn_as2_vtc_actRes_image::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue external-link.svg);\n"
"}\n"
"#btn_gr_cp_save::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue save.svg);\n"
"}\n"
"#btn_gr_cp_add::hover,\n"
"#btn_tc_cp_add::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue plus.svg);\n"
"}\n"
"#btn_gr_cp_edit::hover,\n"
"#btn_tc_cp_edit::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue edit.svg);\n"
"}\n"
"#btn_gr_cp_delete::hover,\n"
"#btn_tc_cp_delete::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue trash-2.svg);\n"
"}\n"
"\n"
"#btn_gr_cp_fave::pressed {\n"
"    icon: url(:/white/icons 24px/white/white star.svg);\n"
"}\n"
"#btn_gr_cp_open::pressed,\n"
"#btn_tc_cp_open::pressed,\n"
"#btn_as2_vtc_actRes_image::pressed {\n"
"    icon: url(:/white/icons 24px/white/white external-link.svg);\n"
"}\n"
"#btn_gr_cp_save::pressed {\n"
"    icon: url(:/white/icons 24px/white/white save.svg);\n"
"}\n"
"#btn_gr_cp_add::pressed,\n"
"#btn_tc_cp_add::pressed {\n"
"    icon: url(:/white/icons 24px/white/white plus.svg);\n"
"}\n"
"#btn_gr_cp_edit::pressed,\n"
"#btn_tc_cp_edit::pressed {\n"
"    icon: url(:/white/icons 24px/white/white edit.svg);\n"
"}\n"
"#btn_gr_cp_delete::pressed,\n"
"#btn_tc_cp_delete::pressed {\n"
"    icon: url(:/white/icons 24px/white/white trash-2.svg);\n"
"}\n"
"\n"
"/* > QPushButton - Aside1 & Aside2 - Images & (X) */\n"
"#btn_as1_tc_actRes_image::hover {\n"
"    icon: url(:/blue/icons 24px/blue/blue image.svg);\n"
"}\n"
"#btn_as1_tc_actRes_image::pressed {\n"
"    icon: url(:/white/icons 24px/white/white image.svg);\n"
"}")
        self.centralwidget = QtWidgets.QWidget(TCMain)
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.area_menu = QtWidgets.QWidget(self.centralwidget)
        self.area_menu.setMinimumSize(QtCore.QSize(255, 0))
        self.area_menu.setMaximumSize(QtCore.QSize(255, 16777215))
        self.area_menu.setObjectName("area_menu")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.area_menu)
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.menu_subContainer = QtWidgets.QFrame(self.area_menu)
        self.menu_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.menu_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.menu_subContainer.setObjectName("menu_subContainer")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.menu_subContainer)
        self.verticalLayout_5.setContentsMargins(10, 10, 0, 10)
        self.verticalLayout_5.setSpacing(50)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.menu_btnGroup_top_container = QtWidgets.QFrame(self.menu_subContainer)
        self.menu_btnGroup_top_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.menu_btnGroup_top_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.menu_btnGroup_top_container.setObjectName("menu_btnGroup_top_container")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.menu_btnGroup_top_container)
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.btn_mn_menu = QtWidgets.QPushButton(self.menu_btnGroup_top_container)
        self.btn_mn_menu.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark menu.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_mn_menu.setIcon(icon1)
        self.btn_mn_menu.setIconSize(QtCore.QSize(24, 24))
        self.btn_mn_menu.setObjectName("btn_mn_menu")
        self.verticalLayout_4.addWidget(self.btn_mn_menu)
        self.verticalLayout_5.addWidget(self.menu_btnGroup_top_container)
        spacerItem = QtWidgets.QSpacerItem(20, 79, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_5.addItem(spacerItem)
        self.menu_btnGroup_mid_container = QtWidgets.QFrame(self.menu_subContainer)
        self.menu_btnGroup_mid_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.menu_btnGroup_mid_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.menu_btnGroup_mid_container.setObjectName("menu_btnGroup_mid_container")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.menu_btnGroup_mid_container)
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.btn_mn_home = QtWidgets.QPushButton(self.menu_btnGroup_mid_container)
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark home.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_mn_home.setIcon(icon2)
        self.btn_mn_home.setIconSize(QtCore.QSize(24, 24))
        self.btn_mn_home.setObjectName("btn_mn_home")
        self.verticalLayout_3.addWidget(self.btn_mn_home)
        self.btn_mn_group = QtWidgets.QPushButton(self.menu_btnGroup_mid_container)
        icon3 = QtGui.QIcon()
        icon3.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark folder.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_mn_group.setIcon(icon3)
        self.btn_mn_group.setIconSize(QtCore.QSize(24, 24))
        self.btn_mn_group.setObjectName("btn_mn_group")
        self.verticalLayout_3.addWidget(self.btn_mn_group)
        self.btn_mn_fave = QtWidgets.QPushButton(self.menu_btnGroup_mid_container)
        icon4 = QtGui.QIcon()
        icon4.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark bookmark.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_mn_fave.setIcon(icon4)
        self.btn_mn_fave.setIconSize(QtCore.QSize(24, 24))
        self.btn_mn_fave.setObjectName("btn_mn_fave")
        self.verticalLayout_3.addWidget(self.btn_mn_fave)
        spacerItem1 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_3.addItem(spacerItem1)
        self.btn_mn_algo = QtWidgets.QPushButton(self.menu_btnGroup_mid_container)
        icon5 = QtGui.QIcon()
        icon5.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark code.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_mn_algo.setIcon(icon5)
        self.btn_mn_algo.setIconSize(QtCore.QSize(24, 24))
        self.btn_mn_algo.setObjectName("btn_mn_algo")
        self.verticalLayout_3.addWidget(self.btn_mn_algo)
        self.verticalLayout_5.addWidget(self.menu_btnGroup_mid_container)
        spacerItem2 = QtWidgets.QSpacerItem(20, 78, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_5.addItem(spacerItem2)
        spacerItem3 = QtWidgets.QSpacerItem(20, 79, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_5.addItem(spacerItem3)
        self.verticalLayout_2.addWidget(self.menu_subContainer)
        self.horizontalLayout.addWidget(self.area_menu)
        self.body_container = QtWidgets.QWidget(self.centralwidget)
        self.body_container.setObjectName("body_container")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.body_container)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.body_subContainer = QtWidgets.QFrame(self.body_container)
        self.body_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_subContainer.setObjectName("body_subContainer")
        self.verticalLayout_6 = QtWidgets.QVBoxLayout(self.body_subContainer)
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.body_header_container = QtWidgets.QWidget(self.body_subContainer)
        self.body_header_container.setObjectName("body_header_container")
        self.verticalLayout_7 = QtWidgets.QVBoxLayout(self.body_header_container)
        self.verticalLayout_7.setContentsMargins(10, 10, 15, 10)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.body_header_subContainer = QtWidgets.QFrame(self.body_header_container)
        self.body_header_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_header_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_header_subContainer.setObjectName("body_header_subContainer")
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout(self.body_header_subContainer)
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.body_header_title_frame = QtWidgets.QFrame(self.body_header_subContainer)
        self.body_header_title_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_header_title_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_header_title_frame.setObjectName("body_header_title_frame")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.body_header_title_frame)
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_2.setSpacing(5)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.body_header_lb_slash = QtWidgets.QLabel(self.body_header_title_frame)
        self.body_header_lb_slash.setObjectName("body_header_lb_slash")
        self.horizontalLayout_2.addWidget(self.body_header_lb_slash)
        self.lb_hdr_title = QtWidgets.QLabel(self.body_header_title_frame)
        self.lb_hdr_title.setObjectName("lb_hdr_title")
        self.horizontalLayout_2.addWidget(self.lb_hdr_title)
        self.horizontalLayout_4.addWidget(self.body_header_title_frame, 0, QtCore.Qt.AlignLeft)
        self.body_header_btnGroup_frame = QtWidgets.QFrame(self.body_header_subContainer)
        self.body_header_btnGroup_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_header_btnGroup_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_header_btnGroup_frame.setObjectName("body_header_btnGroup_frame")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout(self.body_header_btnGroup_frame)
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.btn_hdr_apanel = QtWidgets.QPushButton(self.body_header_btnGroup_frame)
        self.btn_hdr_apanel.setText("")
        icon6 = QtGui.QIcon()
        icon6.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark trello.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_hdr_apanel.setIcon(icon6)
        self.btn_hdr_apanel.setIconSize(QtCore.QSize(24, 24))
        self.btn_hdr_apanel.setObjectName("btn_hdr_apanel")
        self.horizontalLayout_3.addWidget(self.btn_hdr_apanel)
        self.btn_hdr_profile = QtWidgets.QPushButton(self.body_header_btnGroup_frame)
        self.btn_hdr_profile.setText("")
        icon7 = QtGui.QIcon()
        icon7.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark user.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_hdr_profile.setIcon(icon7)
        self.btn_hdr_profile.setIconSize(QtCore.QSize(24, 24))
        self.btn_hdr_profile.setObjectName("btn_hdr_profile")
        self.horizontalLayout_3.addWidget(self.btn_hdr_profile)
        self.btn_hdr_ref = QtWidgets.QPushButton(self.body_header_btnGroup_frame)
        self.btn_hdr_ref.setText("")
        icon8 = QtGui.QIcon()
        icon8.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark info.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_hdr_ref.setIcon(icon8)
        self.btn_hdr_ref.setIconSize(QtCore.QSize(24, 24))
        self.btn_hdr_ref.setObjectName("btn_hdr_ref")
        self.horizontalLayout_3.addWidget(self.btn_hdr_ref)
        self.btn_hdr_settigns = QtWidgets.QPushButton(self.body_header_btnGroup_frame)
        self.btn_hdr_settigns.setText("")
        icon9 = QtGui.QIcon()
        icon9.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark settings.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_hdr_settigns.setIcon(icon9)
        self.btn_hdr_settigns.setIconSize(QtCore.QSize(24, 24))
        self.btn_hdr_settigns.setObjectName("btn_hdr_settigns")
        self.horizontalLayout_3.addWidget(self.btn_hdr_settigns)
        self.horizontalLayout_4.addWidget(self.body_header_btnGroup_frame, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_7.addWidget(self.body_header_subContainer)
        self.verticalLayout_6.addWidget(self.body_header_container)
        self.body_content_container = QtWidgets.QWidget(self.body_subContainer)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.body_content_container.sizePolicy().hasHeightForWidth())
        self.body_content_container.setSizePolicy(sizePolicy)
        self.body_content_container.setObjectName("body_content_container")
        self.verticalLayout_8 = QtWidgets.QVBoxLayout(self.body_content_container)
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.body_content_subContainer = QtWidgets.QFrame(self.body_content_container)
        self.body_content_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_content_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_content_subContainer.setObjectName("body_content_subContainer")
        self.horizontalLayout_7 = QtWidgets.QHBoxLayout(self.body_content_subContainer)
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")
        self.body_content_main_container = QtWidgets.QWidget(self.body_content_subContainer)
        self.body_content_main_container.setObjectName("body_content_main_container")
        self.horizontalLayout_8 = QtWidgets.QHBoxLayout(self.body_content_main_container)
        self.horizontalLayout_8.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_8.setSpacing(15)
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        self.body_content_main_subContainer = QtWidgets.QFrame(self.body_content_main_container)
        self.body_content_main_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_content_main_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_content_main_subContainer.setObjectName("body_content_main_subContainer")
        self.verticalLayout_13 = QtWidgets.QVBoxLayout(self.body_content_main_subContainer)
        self.verticalLayout_13.setContentsMargins(15, 15, 15, 15)
        self.verticalLayout_13.setSpacing(15)
        self.verticalLayout_13.setObjectName("verticalLayout_13")
        self.body_content_main_frame = QtWidgets.QWidget(self.body_content_main_subContainer)
        self.body_content_main_frame.setObjectName("body_content_main_frame")
        self.verticalLayout_18 = QtWidgets.QVBoxLayout(self.body_content_main_frame)
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_18.setSpacing(0)
        self.verticalLayout_18.setObjectName("verticalLayout_18")
        self.swget_main = QtWidgets.QStackedWidget(self.body_content_main_frame)
        self.swget_main.setObjectName("swget_main")
        self.bc_main_home_page = QtWidgets.QWidget()
        self.bc_main_home_page.setObjectName("bc_main_home_page")
        self.verticalLayout_19 = QtWidgets.QVBoxLayout(self.bc_main_home_page)
        self.verticalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_19.setSpacing(0)
        self.verticalLayout_19.setObjectName("verticalLayout_19")
        self.bc_main_home_container = QtWidgets.QWidget(self.bc_main_home_page)
        self.bc_main_home_container.setObjectName("bc_main_home_container")
        self.verticalLayout_33 = QtWidgets.QVBoxLayout(self.bc_main_home_container)
        self.verticalLayout_33.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_33.setSpacing(0)
        self.verticalLayout_33.setObjectName("verticalLayout_33")
        self.bc_main_home_subContainer = QtWidgets.QWidget(self.bc_main_home_container)
        self.bc_main_home_subContainer.setObjectName("bc_main_home_subContainer")
        self.verticalLayout_37 = QtWidgets.QVBoxLayout(self.bc_main_home_subContainer)
        self.verticalLayout_37.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_37.setSpacing(0)
        self.verticalLayout_37.setObjectName("verticalLayout_37")
        self.bc_main_home_top_container = QtWidgets.QWidget(self.bc_main_home_subContainer)
        self.bc_main_home_top_container.setObjectName("bc_main_home_top_container")
        self.verticalLayout_38 = QtWidgets.QVBoxLayout(self.bc_main_home_top_container)
        self.verticalLayout_38.setContentsMargins(0, 15, 0, 25)
        self.verticalLayout_38.setSpacing(0)
        self.verticalLayout_38.setObjectName("verticalLayout_38")
        self.lb_hm_title = QtWidgets.QLabel(self.bc_main_home_top_container)
        self.lb_hm_title.setObjectName("lb_hm_title")
        self.verticalLayout_38.addWidget(self.lb_hm_title)
        self.verticalLayout_37.addWidget(self.bc_main_home_top_container, 0, QtCore.Qt.AlignHCenter)
        self.bc_main_home_mid_container = QtWidgets.QWidget(self.bc_main_home_subContainer)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bc_main_home_mid_container.sizePolicy().hasHeightForWidth())
        self.bc_main_home_mid_container.setSizePolicy(sizePolicy)
        self.bc_main_home_mid_container.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.bc_main_home_mid_container.setObjectName("bc_main_home_mid_container")
        self.verticalLayout_39 = QtWidgets.QVBoxLayout(self.bc_main_home_mid_container)
        self.verticalLayout_39.setContentsMargins(10, 10, 10, 10)
        self.verticalLayout_39.setSpacing(25)
        self.verticalLayout_39.setObjectName("verticalLayout_39")
        self.bc_main_home_section1_frame = QtWidgets.QFrame(self.bc_main_home_mid_container)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bc_main_home_section1_frame.sizePolicy().hasHeightForWidth())
        self.bc_main_home_section1_frame.setSizePolicy(sizePolicy)
        self.bc_main_home_section1_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section1_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section1_frame.setObjectName("bc_main_home_section1_frame")
        self.verticalLayout_40 = QtWidgets.QVBoxLayout(self.bc_main_home_section1_frame)
        self.verticalLayout_40.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_40.setSpacing(10)
        self.verticalLayout_40.setObjectName("verticalLayout_40")
        self.bc_main_home_section1_title = QtWidgets.QFrame(self.bc_main_home_section1_frame)
        self.bc_main_home_section1_title.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section1_title.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section1_title.setObjectName("bc_main_home_section1_title")
        self.horizontalLayout_15 = QtWidgets.QHBoxLayout(self.bc_main_home_section1_title)
        self.horizontalLayout_15.setContentsMargins(12, 12, 12, 12)
        self.horizontalLayout_15.setSpacing(10)
        self.horizontalLayout_15.setObjectName("horizontalLayout_15")
        self.lb_hm_s1_icon = QtWidgets.QLabel(self.bc_main_home_section1_title)
        self.lb_hm_s1_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_hm_s1_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_hm_s1_icon.setText("")
        self.lb_hm_s1_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark search.svg"))
        self.lb_hm_s1_icon.setScaledContents(True)
        self.lb_hm_s1_icon.setObjectName("lb_hm_s1_icon")
        self.horizontalLayout_15.addWidget(self.lb_hm_s1_icon)
        self.lb_hm_s1_title = QtWidgets.QLabel(self.bc_main_home_section1_title)
        self.lb_hm_s1_title.setObjectName("lb_hm_s1_title")
        self.horizontalLayout_15.addWidget(self.lb_hm_s1_title)
        self.verticalLayout_40.addWidget(self.bc_main_home_section1_title)
        self.bc_main_home_section1_content = QtWidgets.QFrame(self.bc_main_home_section1_frame)
        self.bc_main_home_section1_content.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section1_content.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section1_content.setObjectName("bc_main_home_section1_content")
        self.verticalLayout_41 = QtWidgets.QVBoxLayout(self.bc_main_home_section1_content)
        self.verticalLayout_41.setContentsMargins(15, 0, 15, 0)
        self.verticalLayout_41.setSpacing(0)
        self.verticalLayout_41.setObjectName("verticalLayout_41")
        self.bc_main_home_section1_sArea = QtWidgets.QScrollArea(self.bc_main_home_section1_content)
        self.bc_main_home_section1_sArea.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.bc_main_home_section1_sArea.setWidgetResizable(True)
        self.bc_main_home_section1_sArea.setObjectName("bc_main_home_section1_sArea")
        self.bc_main_home_section1_sAreaContainer = QtWidgets.QWidget()
        self.bc_main_home_section1_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 108, 1460))
        self.bc_main_home_section1_sAreaContainer.setObjectName("bc_main_home_section1_sAreaContainer")
        self.verticalLayout_47 = QtWidgets.QVBoxLayout(self.bc_main_home_section1_sAreaContainer)
        self.verticalLayout_47.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_47.setSpacing(0)
        self.verticalLayout_47.setObjectName("verticalLayout_47")
        self.bc_main_home_section1_sAreaContainer_frame = QtWidgets.QFrame(self.bc_main_home_section1_sAreaContainer)
        self.bc_main_home_section1_sAreaContainer_frame.setMinimumSize(QtCore.QSize(0, 150))
        self.bc_main_home_section1_sAreaContainer_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section1_sAreaContainer_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section1_sAreaContainer_frame.setObjectName("bc_main_home_section1_sAreaContainer_frame")
        self.verticalLayout_42 = QtWidgets.QVBoxLayout(self.bc_main_home_section1_sAreaContainer_frame)
        self.verticalLayout_42.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_42.setSpacing(0)
        self.verticalLayout_42.setObjectName("verticalLayout_42")
        self.lb_hm_s1_text = QtWidgets.QLabel(self.bc_main_home_section1_sAreaContainer_frame)
        self.lb_hm_s1_text.setWordWrap(True)
        self.lb_hm_s1_text.setObjectName("lb_hm_s1_text")
        self.verticalLayout_42.addWidget(self.lb_hm_s1_text)
        self.verticalLayout_47.addWidget(self.bc_main_home_section1_sAreaContainer_frame, 0, QtCore.Qt.AlignTop)
        self.bc_main_home_section1_sArea.setWidget(self.bc_main_home_section1_sAreaContainer)
        self.verticalLayout_41.addWidget(self.bc_main_home_section1_sArea)
        self.verticalLayout_40.addWidget(self.bc_main_home_section1_content)
        self.verticalLayout_39.addWidget(self.bc_main_home_section1_frame)
        self.bc_main_home_section2_frame = QtWidgets.QFrame(self.bc_main_home_mid_container)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bc_main_home_section2_frame.sizePolicy().hasHeightForWidth())
        self.bc_main_home_section2_frame.setSizePolicy(sizePolicy)
        self.bc_main_home_section2_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section2_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section2_frame.setObjectName("bc_main_home_section2_frame")
        self.verticalLayout_43 = QtWidgets.QVBoxLayout(self.bc_main_home_section2_frame)
        self.verticalLayout_43.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_43.setSpacing(10)
        self.verticalLayout_43.setObjectName("verticalLayout_43")
        self.bc_main_home_section2_title = QtWidgets.QFrame(self.bc_main_home_section2_frame)
        self.bc_main_home_section2_title.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section2_title.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section2_title.setObjectName("bc_main_home_section2_title")
        self.horizontalLayout_16 = QtWidgets.QHBoxLayout(self.bc_main_home_section2_title)
        self.horizontalLayout_16.setContentsMargins(12, 12, 12, 12)
        self.horizontalLayout_16.setSpacing(10)
        self.horizontalLayout_16.setObjectName("horizontalLayout_16")
        self.lb_hm_s2_icon = QtWidgets.QLabel(self.bc_main_home_section2_title)
        self.lb_hm_s2_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_hm_s2_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_hm_s2_icon.setText("")
        self.lb_hm_s2_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark search.svg"))
        self.lb_hm_s2_icon.setScaledContents(True)
        self.lb_hm_s2_icon.setObjectName("lb_hm_s2_icon")
        self.horizontalLayout_16.addWidget(self.lb_hm_s2_icon)
        self.lb_hm_s2_title = QtWidgets.QLabel(self.bc_main_home_section2_title)
        self.lb_hm_s2_title.setObjectName("lb_hm_s2_title")
        self.horizontalLayout_16.addWidget(self.lb_hm_s2_title)
        self.verticalLayout_43.addWidget(self.bc_main_home_section2_title)
        self.bc_main_home_section2_content = QtWidgets.QFrame(self.bc_main_home_section2_frame)
        self.bc_main_home_section2_content.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section2_content.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section2_content.setObjectName("bc_main_home_section2_content")
        self.verticalLayout_44 = QtWidgets.QVBoxLayout(self.bc_main_home_section2_content)
        self.verticalLayout_44.setContentsMargins(15, 0, 15, 0)
        self.verticalLayout_44.setSpacing(0)
        self.verticalLayout_44.setObjectName("verticalLayout_44")
        self.bc_main_home_section2_sArea = QtWidgets.QScrollArea(self.bc_main_home_section2_content)
        self.bc_main_home_section2_sArea.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.bc_main_home_section2_sArea.setWidgetResizable(True)
        self.bc_main_home_section2_sArea.setObjectName("bc_main_home_section2_sArea")
        self.bc_main_home_section2_sAreaContainer = QtWidgets.QWidget()
        self.bc_main_home_section2_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 100, 880))
        self.bc_main_home_section2_sAreaContainer.setObjectName("bc_main_home_section2_sAreaContainer")
        self.verticalLayout_46 = QtWidgets.QVBoxLayout(self.bc_main_home_section2_sAreaContainer)
        self.verticalLayout_46.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_46.setSpacing(0)
        self.verticalLayout_46.setObjectName("verticalLayout_46")
        self.bc_main_home_section2_sAreaContainer_frame = QtWidgets.QFrame(self.bc_main_home_section2_sAreaContainer)
        self.bc_main_home_section2_sAreaContainer_frame.setMinimumSize(QtCore.QSize(0, 150))
        self.bc_main_home_section2_sAreaContainer_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_home_section2_sAreaContainer_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_home_section2_sAreaContainer_frame.setObjectName("bc_main_home_section2_sAreaContainer_frame")
        self.verticalLayout_45 = QtWidgets.QVBoxLayout(self.bc_main_home_section2_sAreaContainer_frame)
        self.verticalLayout_45.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_45.setSpacing(0)
        self.verticalLayout_45.setObjectName("verticalLayout_45")
        self.lb_hm_s2_text = QtWidgets.QLabel(self.bc_main_home_section2_sAreaContainer_frame)
        self.lb_hm_s2_text.setWordWrap(True)
        self.lb_hm_s2_text.setObjectName("lb_hm_s2_text")
        self.verticalLayout_45.addWidget(self.lb_hm_s2_text)
        self.verticalLayout_46.addWidget(self.bc_main_home_section2_sAreaContainer_frame, 0, QtCore.Qt.AlignTop)
        self.bc_main_home_section2_sArea.setWidget(self.bc_main_home_section2_sAreaContainer)
        self.verticalLayout_44.addWidget(self.bc_main_home_section2_sArea)
        self.verticalLayout_43.addWidget(self.bc_main_home_section2_content)
        self.verticalLayout_39.addWidget(self.bc_main_home_section2_frame)
        self.verticalLayout_37.addWidget(self.bc_main_home_mid_container)
        self.verticalLayout_33.addWidget(self.bc_main_home_subContainer, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_19.addWidget(self.bc_main_home_container)
        self.swget_main.addWidget(self.bc_main_home_page)
        self.bc_main_groups_page = QtWidgets.QWidget()
        self.bc_main_groups_page.setObjectName("bc_main_groups_page")
        self.verticalLayout_20 = QtWidgets.QVBoxLayout(self.bc_main_groups_page)
        self.verticalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_20.setSpacing(0)
        self.verticalLayout_20.setObjectName("verticalLayout_20")
        self.bc_main_groups_container = QtWidgets.QWidget(self.bc_main_groups_page)
        self.bc_main_groups_container.setObjectName("bc_main_groups_container")
        self.verticalLayout_36 = QtWidgets.QVBoxLayout(self.bc_main_groups_container)
        self.verticalLayout_36.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_36.setSpacing(0)
        self.verticalLayout_36.setObjectName("verticalLayout_36")
        self.bc_main_groups_subContainer = QtWidgets.QWidget(self.bc_main_groups_container)
        self.bc_main_groups_subContainer.setObjectName("bc_main_groups_subContainer")
        self.verticalLayout_48 = QtWidgets.QVBoxLayout(self.bc_main_groups_subContainer)
        self.verticalLayout_48.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_48.setSpacing(0)
        self.verticalLayout_48.setObjectName("verticalLayout_48")
        self.bc_main_groups_top_container = QtWidgets.QWidget(self.bc_main_groups_subContainer)
        self.bc_main_groups_top_container.setObjectName("bc_main_groups_top_container")
        self.verticalLayout_49 = QtWidgets.QVBoxLayout(self.bc_main_groups_top_container)
        self.verticalLayout_49.setContentsMargins(0, 15, 0, 25)
        self.verticalLayout_49.setSpacing(0)
        self.verticalLayout_49.setObjectName("verticalLayout_49")
        self.lb_gr_title = QtWidgets.QLabel(self.bc_main_groups_top_container)
        self.lb_gr_title.setObjectName("lb_gr_title")
        self.verticalLayout_49.addWidget(self.lb_gr_title)
        self.verticalLayout_48.addWidget(self.bc_main_groups_top_container, 0, QtCore.Qt.AlignHCenter)
        self.bc_main_groups_mid_container = QtWidgets.QWidget(self.bc_main_groups_subContainer)
        self.bc_main_groups_mid_container.setObjectName("bc_main_groups_mid_container")
        self.verticalLayout_50 = QtWidgets.QVBoxLayout(self.bc_main_groups_mid_container)
        self.verticalLayout_50.setContentsMargins(10, 10, 10, 10)
        self.verticalLayout_50.setSpacing(25)
        self.verticalLayout_50.setObjectName("verticalLayout_50")
        self.bc_main_groups_title_container = QtWidgets.QWidget(self.bc_main_groups_mid_container)
        self.bc_main_groups_title_container.setObjectName("bc_main_groups_title_container")
        self.verticalLayout_51 = QtWidgets.QVBoxLayout(self.bc_main_groups_title_container)
        self.verticalLayout_51.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_51.setSpacing(10)
        self.verticalLayout_51.setObjectName("verticalLayout_51")
        self.bc_main_groups_main_cpanel = QtWidgets.QFrame(self.bc_main_groups_title_container)
        self.bc_main_groups_main_cpanel.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_groups_main_cpanel.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_groups_main_cpanel.setObjectName("bc_main_groups_main_cpanel")
        self.verticalLayout_55 = QtWidgets.QVBoxLayout(self.bc_main_groups_main_cpanel)
        self.verticalLayout_55.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_55.setSpacing(0)
        self.verticalLayout_55.setObjectName("verticalLayout_55")
        self.bc_main_groups_main_cpanel_frame = QtWidgets.QFrame(self.bc_main_groups_main_cpanel)
        self.bc_main_groups_main_cpanel_frame.setMinimumSize(QtCore.QSize(0, 0))
        self.bc_main_groups_main_cpanel_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_groups_main_cpanel_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_groups_main_cpanel_frame.setObjectName("bc_main_groups_main_cpanel_frame")
        self.horizontalLayout_18 = QtWidgets.QHBoxLayout(self.bc_main_groups_main_cpanel_frame)
        self.horizontalLayout_18.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_18.setSpacing(15)
        self.horizontalLayout_18.setObjectName("horizontalLayout_18")
        self.bc_main_groups_cpanel_title_frame = QtWidgets.QFrame(self.bc_main_groups_main_cpanel_frame)
        self.bc_main_groups_cpanel_title_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_groups_cpanel_title_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_groups_cpanel_title_frame.setObjectName("bc_main_groups_cpanel_title_frame")
        self.horizontalLayout_19 = QtWidgets.QHBoxLayout(self.bc_main_groups_cpanel_title_frame)
        self.horizontalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_19.setSpacing(10)
        self.horizontalLayout_19.setObjectName("horizontalLayout_19")
        self.lb_gr_cp_icon = QtWidgets.QLabel(self.bc_main_groups_cpanel_title_frame)
        self.lb_gr_cp_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_gr_cp_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_gr_cp_icon.setText("")
        self.lb_gr_cp_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark trello.svg"))
        self.lb_gr_cp_icon.setScaledContents(True)
        self.lb_gr_cp_icon.setObjectName("lb_gr_cp_icon")
        self.horizontalLayout_19.addWidget(self.lb_gr_cp_icon)
        self.lb_gr_cp_title = QtWidgets.QLabel(self.bc_main_groups_cpanel_title_frame)
        self.lb_gr_cp_title.setObjectName("lb_gr_cp_title")
        self.horizontalLayout_19.addWidget(self.lb_gr_cp_title)
        self.horizontalLayout_18.addWidget(self.bc_main_groups_cpanel_title_frame, 0, QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.bc_main_groups_cpanel_btnGroup_frame = QtWidgets.QFrame(self.bc_main_groups_main_cpanel_frame)
        self.bc_main_groups_cpanel_btnGroup_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_groups_cpanel_btnGroup_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_groups_cpanel_btnGroup_frame.setObjectName("bc_main_groups_cpanel_btnGroup_frame")
        self.horizontalLayout_20 = QtWidgets.QHBoxLayout(self.bc_main_groups_cpanel_btnGroup_frame)
        self.horizontalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_20.setSpacing(0)
        self.horizontalLayout_20.setObjectName("horizontalLayout_20")
        self.btn_gr_cp_fave = QtWidgets.QPushButton(self.bc_main_groups_cpanel_btnGroup_frame)
        self.btn_gr_cp_fave.setText("")
        icon10 = QtGui.QIcon()
        icon10.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark star.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_gr_cp_fave.setIcon(icon10)
        self.btn_gr_cp_fave.setIconSize(QtCore.QSize(24, 24))
        self.btn_gr_cp_fave.setObjectName("btn_gr_cp_fave")
        self.horizontalLayout_20.addWidget(self.btn_gr_cp_fave)
        self.btn_gr_cp_open = QtWidgets.QPushButton(self.bc_main_groups_cpanel_btnGroup_frame)
        self.btn_gr_cp_open.setText("")
        icon11 = QtGui.QIcon()
        icon11.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark external-link.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_gr_cp_open.setIcon(icon11)
        self.btn_gr_cp_open.setIconSize(QtCore.QSize(24, 24))
        self.btn_gr_cp_open.setObjectName("btn_gr_cp_open")
        self.horizontalLayout_20.addWidget(self.btn_gr_cp_open)
        self.btn_gr_cp_save = QtWidgets.QPushButton(self.bc_main_groups_cpanel_btnGroup_frame)
        self.btn_gr_cp_save.setText("")
        icon12 = QtGui.QIcon()
        icon12.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark save.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_gr_cp_save.setIcon(icon12)
        self.btn_gr_cp_save.setIconSize(QtCore.QSize(24, 24))
        self.btn_gr_cp_save.setObjectName("btn_gr_cp_save")
        self.horizontalLayout_20.addWidget(self.btn_gr_cp_save)
        self.btn_gr_cp_add = QtWidgets.QPushButton(self.bc_main_groups_cpanel_btnGroup_frame)
        self.btn_gr_cp_add.setText("")
        icon13 = QtGui.QIcon()
        icon13.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark plus.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_gr_cp_add.setIcon(icon13)
        self.btn_gr_cp_add.setIconSize(QtCore.QSize(24, 24))
        self.btn_gr_cp_add.setObjectName("btn_gr_cp_add")
        self.horizontalLayout_20.addWidget(self.btn_gr_cp_add)
        self.btn_gr_cp_edit = QtWidgets.QPushButton(self.bc_main_groups_cpanel_btnGroup_frame)
        self.btn_gr_cp_edit.setText("")
        icon14 = QtGui.QIcon()
        icon14.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark edit.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_gr_cp_edit.setIcon(icon14)
        self.btn_gr_cp_edit.setIconSize(QtCore.QSize(24, 24))
        self.btn_gr_cp_edit.setObjectName("btn_gr_cp_edit")
        self.horizontalLayout_20.addWidget(self.btn_gr_cp_edit)
        self.btn_gr_cp_delete = QtWidgets.QPushButton(self.bc_main_groups_cpanel_btnGroup_frame)
        self.btn_gr_cp_delete.setText("")
        icon15 = QtGui.QIcon()
        icon15.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark trash-2.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_gr_cp_delete.setIcon(icon15)
        self.btn_gr_cp_delete.setIconSize(QtCore.QSize(24, 24))
        self.btn_gr_cp_delete.setObjectName("btn_gr_cp_delete")
        self.horizontalLayout_20.addWidget(self.btn_gr_cp_delete)
        self.horizontalLayout_18.addWidget(self.bc_main_groups_cpanel_btnGroup_frame, 0, QtCore.Qt.AlignRight|QtCore.Qt.AlignTop)
        self.verticalLayout_55.addWidget(self.bc_main_groups_main_cpanel_frame, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_51.addWidget(self.bc_main_groups_main_cpanel, 0, QtCore.Qt.AlignTop)
        self.bc_main_groups_main_info_container = QtWidgets.QFrame(self.bc_main_groups_title_container)
        self.bc_main_groups_main_info_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_groups_main_info_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_groups_main_info_container.setObjectName("bc_main_groups_main_info_container")
        self.verticalLayout_54 = QtWidgets.QVBoxLayout(self.bc_main_groups_main_info_container)
        self.verticalLayout_54.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_54.setSpacing(0)
        self.verticalLayout_54.setObjectName("verticalLayout_54")
        self.bc_main_groups_main_info_subContainer = QtWidgets.QFrame(self.bc_main_groups_main_info_container)
        self.bc_main_groups_main_info_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_groups_main_info_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_groups_main_info_subContainer.setObjectName("bc_main_groups_main_info_subContainer")
        self.horizontalLayout_17 = QtWidgets.QHBoxLayout(self.bc_main_groups_main_info_subContainer)
        self.horizontalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_17.setSpacing(0)
        self.horizontalLayout_17.setObjectName("horizontalLayout_17")
        self.lb_gr_select_title = QtWidgets.QLabel(self.bc_main_groups_main_info_subContainer)
        self.lb_gr_select_title.setObjectName("lb_gr_select_title")
        self.horizontalLayout_17.addWidget(self.lb_gr_select_title)
        self.lb_gr_select_group = QtWidgets.QLabel(self.bc_main_groups_main_info_subContainer)
        self.lb_gr_select_group.setObjectName("lb_gr_select_group")
        self.horizontalLayout_17.addWidget(self.lb_gr_select_group)
        self.verticalLayout_54.addWidget(self.bc_main_groups_main_info_subContainer, 0, QtCore.Qt.AlignLeft)
        self.verticalLayout_51.addWidget(self.bc_main_groups_main_info_container, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_50.addWidget(self.bc_main_groups_title_container, 0, QtCore.Qt.AlignTop)
        self.bc_main_groups_main_container = QtWidgets.QWidget(self.bc_main_groups_mid_container)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bc_main_groups_main_container.sizePolicy().hasHeightForWidth())
        self.bc_main_groups_main_container.setSizePolicy(sizePolicy)
        self.bc_main_groups_main_container.setObjectName("bc_main_groups_main_container")
        self.verticalLayout_52 = QtWidgets.QVBoxLayout(self.bc_main_groups_main_container)
        self.verticalLayout_52.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_52.setSpacing(20)
        self.verticalLayout_52.setObjectName("verticalLayout_52")
        self.bc_main_groups_main_sArea = QtWidgets.QScrollArea(self.bc_main_groups_main_container)
        self.bc_main_groups_main_sArea.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.bc_main_groups_main_sArea.setWidgetResizable(True)
        self.bc_main_groups_main_sArea.setObjectName("bc_main_groups_main_sArea")
        self.bc_main_groups_main_sAreaContainer = QtWidgets.QWidget()
        self.bc_main_groups_main_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 763, 350))
        self.bc_main_groups_main_sAreaContainer.setObjectName("bc_main_groups_main_sAreaContainer")
        self.verticalLayout_53 = QtWidgets.QVBoxLayout(self.bc_main_groups_main_sAreaContainer)
        self.verticalLayout_53.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_53.setSpacing(0)
        self.verticalLayout_53.setObjectName("verticalLayout_53")
        self.lb_group_info = QtWidgets.QLabel(self.bc_main_groups_main_sAreaContainer)
        self.lb_group_info.setAlignment(QtCore.Qt.AlignCenter)
        self.lb_group_info.setWordWrap(True)
        self.lb_group_info.setObjectName("lb_group_info")
        self.verticalLayout_53.addWidget(self.lb_group_info, 0, QtCore.Qt.AlignTop)
        self.bc_main_groups_main_content = QtWidgets.QWidget(self.bc_main_groups_main_sAreaContainer)
        self.bc_main_groups_main_content.setMinimumSize(QtCore.QSize(0, 0))
        self.bc_main_groups_main_content.setObjectName("bc_main_groups_main_content")
        self.verticalLayout_56 = QtWidgets.QVBoxLayout(self.bc_main_groups_main_content)
        self.verticalLayout_56.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_56.setSpacing(15)
        self.verticalLayout_56.setObjectName("verticalLayout_56")
        self.verticalLayout_53.addWidget(self.bc_main_groups_main_content, 0, QtCore.Qt.AlignTop)
        self.bc_main_groups_main_sArea.setWidget(self.bc_main_groups_main_sAreaContainer)
        self.verticalLayout_52.addWidget(self.bc_main_groups_main_sArea)
        self.verticalLayout_50.addWidget(self.bc_main_groups_main_container)
        self.verticalLayout_48.addWidget(self.bc_main_groups_mid_container)
        self.verticalLayout_36.addWidget(self.bc_main_groups_subContainer)
        self.verticalLayout_20.addWidget(self.bc_main_groups_container)
        self.swget_main.addWidget(self.bc_main_groups_page)
        self.bc_main_testcase_page = QtWidgets.QWidget()
        self.bc_main_testcase_page.setObjectName("bc_main_testcase_page")
        self.verticalLayout_21 = QtWidgets.QVBoxLayout(self.bc_main_testcase_page)
        self.verticalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_21.setSpacing(0)
        self.verticalLayout_21.setObjectName("verticalLayout_21")
        self.bc_main_testcase_container = QtWidgets.QWidget(self.bc_main_testcase_page)
        self.bc_main_testcase_container.setObjectName("bc_main_testcase_container")
        self.verticalLayout_35 = QtWidgets.QVBoxLayout(self.bc_main_testcase_container)
        self.verticalLayout_35.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_35.setSpacing(0)
        self.verticalLayout_35.setObjectName("verticalLayout_35")
        self.bc_main_testcase_subContainer = QtWidgets.QWidget(self.bc_main_testcase_container)
        self.bc_main_testcase_subContainer.setObjectName("bc_main_testcase_subContainer")
        self.verticalLayout_57 = QtWidgets.QVBoxLayout(self.bc_main_testcase_subContainer)
        self.verticalLayout_57.setContentsMargins(0, -1, 0, 0)
        self.verticalLayout_57.setSpacing(0)
        self.verticalLayout_57.setObjectName("verticalLayout_57")
        self.bc_main_testcase_top_container = QtWidgets.QWidget(self.bc_main_testcase_subContainer)
        self.bc_main_testcase_top_container.setObjectName("bc_main_testcase_top_container")
        self.verticalLayout_58 = QtWidgets.QVBoxLayout(self.bc_main_testcase_top_container)
        self.verticalLayout_58.setContentsMargins(0, 15, 0, 25)
        self.verticalLayout_58.setSpacing(0)
        self.verticalLayout_58.setObjectName("verticalLayout_58")
        self.lb_tc_title = QtWidgets.QLabel(self.bc_main_testcase_top_container)
        self.lb_tc_title.setObjectName("lb_tc_title")
        self.verticalLayout_58.addWidget(self.lb_tc_title)
        self.lb_tc_name = QtWidgets.QLabel(self.bc_main_testcase_top_container)
        self.lb_tc_name.setObjectName("lb_tc_name")
        self.verticalLayout_58.addWidget(self.lb_tc_name)
        self.verticalLayout_57.addWidget(self.bc_main_testcase_top_container)
        self.bc_main_testcase_mid_container = QtWidgets.QWidget(self.bc_main_testcase_subContainer)
        self.bc_main_testcase_mid_container.setObjectName("bc_main_testcase_mid_container")
        self.verticalLayout_59 = QtWidgets.QVBoxLayout(self.bc_main_testcase_mid_container)
        self.verticalLayout_59.setContentsMargins(10, 10, 10, 10)
        self.verticalLayout_59.setSpacing(25)
        self.verticalLayout_59.setObjectName("verticalLayout_59")
        self.bc_main_testcase_title_container = QtWidgets.QWidget(self.bc_main_testcase_mid_container)
        self.bc_main_testcase_title_container.setObjectName("bc_main_testcase_title_container")
        self.verticalLayout_61 = QtWidgets.QVBoxLayout(self.bc_main_testcase_title_container)
        self.verticalLayout_61.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_61.setSpacing(10)
        self.verticalLayout_61.setObjectName("verticalLayout_61")
        self.bc_main_testcase_main_cpanel = QtWidgets.QFrame(self.bc_main_testcase_title_container)
        self.bc_main_testcase_main_cpanel.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_testcase_main_cpanel.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_testcase_main_cpanel.setObjectName("bc_main_testcase_main_cpanel")
        self.horizontalLayout_24 = QtWidgets.QHBoxLayout(self.bc_main_testcase_main_cpanel)
        self.horizontalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_24.setSpacing(0)
        self.horizontalLayout_24.setObjectName("horizontalLayout_24")
        self.bc_main_testcase_main_cpanel_frame = QtWidgets.QFrame(self.bc_main_testcase_main_cpanel)
        self.bc_main_testcase_main_cpanel_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_testcase_main_cpanel_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_testcase_main_cpanel_frame.setObjectName("bc_main_testcase_main_cpanel_frame")
        self.horizontalLayout_25 = QtWidgets.QHBoxLayout(self.bc_main_testcase_main_cpanel_frame)
        self.horizontalLayout_25.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_25.setSpacing(15)
        self.horizontalLayout_25.setObjectName("horizontalLayout_25")
        self.bc_main_testcase_cpanel_title_frame = QtWidgets.QFrame(self.bc_main_testcase_main_cpanel_frame)
        self.bc_main_testcase_cpanel_title_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_testcase_cpanel_title_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_testcase_cpanel_title_frame.setObjectName("bc_main_testcase_cpanel_title_frame")
        self.horizontalLayout_23 = QtWidgets.QHBoxLayout(self.bc_main_testcase_cpanel_title_frame)
        self.horizontalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_23.setSpacing(10)
        self.horizontalLayout_23.setObjectName("horizontalLayout_23")
        self.lb_tc_cp_icon = QtWidgets.QLabel(self.bc_main_testcase_cpanel_title_frame)
        self.lb_tc_cp_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_tc_cp_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_tc_cp_icon.setText("")
        self.lb_tc_cp_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark trello.svg"))
        self.lb_tc_cp_icon.setScaledContents(True)
        self.lb_tc_cp_icon.setObjectName("lb_tc_cp_icon")
        self.horizontalLayout_23.addWidget(self.lb_tc_cp_icon)
        self.lb_tc_cp_title = QtWidgets.QLabel(self.bc_main_testcase_cpanel_title_frame)
        self.lb_tc_cp_title.setObjectName("lb_tc_cp_title")
        self.horizontalLayout_23.addWidget(self.lb_tc_cp_title)
        self.horizontalLayout_25.addWidget(self.bc_main_testcase_cpanel_title_frame, 0, QtCore.Qt.AlignLeft)
        self.bc_main_testcase_cpanel_btnGroup_frame = QtWidgets.QFrame(self.bc_main_testcase_main_cpanel_frame)
        self.bc_main_testcase_cpanel_btnGroup_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_testcase_cpanel_btnGroup_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_testcase_cpanel_btnGroup_frame.setObjectName("bc_main_testcase_cpanel_btnGroup_frame")
        self.horizontalLayout_22 = QtWidgets.QHBoxLayout(self.bc_main_testcase_cpanel_btnGroup_frame)
        self.horizontalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_22.setSpacing(0)
        self.horizontalLayout_22.setObjectName("horizontalLayout_22")
        self.btn_tc_cp_open = QtWidgets.QPushButton(self.bc_main_testcase_cpanel_btnGroup_frame)
        self.btn_tc_cp_open.setText("")
        self.btn_tc_cp_open.setIcon(icon11)
        self.btn_tc_cp_open.setIconSize(QtCore.QSize(24, 24))
        self.btn_tc_cp_open.setObjectName("btn_tc_cp_open")
        self.horizontalLayout_22.addWidget(self.btn_tc_cp_open)
        self.btn_tc_cp_add = QtWidgets.QPushButton(self.bc_main_testcase_cpanel_btnGroup_frame)
        self.btn_tc_cp_add.setText("")
        self.btn_tc_cp_add.setIcon(icon13)
        self.btn_tc_cp_add.setIconSize(QtCore.QSize(24, 24))
        self.btn_tc_cp_add.setObjectName("btn_tc_cp_add")
        self.horizontalLayout_22.addWidget(self.btn_tc_cp_add)
        self.btn_tc_cp_edit = QtWidgets.QPushButton(self.bc_main_testcase_cpanel_btnGroup_frame)
        self.btn_tc_cp_edit.setText("")
        self.btn_tc_cp_edit.setIcon(icon14)
        self.btn_tc_cp_edit.setIconSize(QtCore.QSize(24, 24))
        self.btn_tc_cp_edit.setObjectName("btn_tc_cp_edit")
        self.horizontalLayout_22.addWidget(self.btn_tc_cp_edit)
        self.btn_tc_cp_delete = QtWidgets.QPushButton(self.bc_main_testcase_cpanel_btnGroup_frame)
        self.btn_tc_cp_delete.setText("")
        self.btn_tc_cp_delete.setIcon(icon15)
        self.btn_tc_cp_delete.setIconSize(QtCore.QSize(24, 24))
        self.btn_tc_cp_delete.setObjectName("btn_tc_cp_delete")
        self.horizontalLayout_22.addWidget(self.btn_tc_cp_delete)
        self.horizontalLayout_25.addWidget(self.bc_main_testcase_cpanel_btnGroup_frame, 0, QtCore.Qt.AlignRight)
        self.horizontalLayout_24.addWidget(self.bc_main_testcase_main_cpanel_frame)
        self.verticalLayout_61.addWidget(self.bc_main_testcase_main_cpanel)
        self.bc_main_testcase_main_info_container = QtWidgets.QFrame(self.bc_main_testcase_title_container)
        self.bc_main_testcase_main_info_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_testcase_main_info_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_testcase_main_info_container.setObjectName("bc_main_testcase_main_info_container")
        self.verticalLayout_62 = QtWidgets.QVBoxLayout(self.bc_main_testcase_main_info_container)
        self.verticalLayout_62.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_62.setSpacing(0)
        self.verticalLayout_62.setObjectName("verticalLayout_62")
        self.bc_main_testcase_main_info_subContainer = QtWidgets.QFrame(self.bc_main_testcase_main_info_container)
        self.bc_main_testcase_main_info_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_main_testcase_main_info_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_main_testcase_main_info_subContainer.setObjectName("bc_main_testcase_main_info_subContainer")
        self.horizontalLayout_21 = QtWidgets.QHBoxLayout(self.bc_main_testcase_main_info_subContainer)
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_21.setSpacing(0)
        self.horizontalLayout_21.setObjectName("horizontalLayout_21")
        self.lb_tc_select_title = QtWidgets.QLabel(self.bc_main_testcase_main_info_subContainer)
        self.lb_tc_select_title.setObjectName("lb_tc_select_title")
        self.horizontalLayout_21.addWidget(self.lb_tc_select_title)
        self.lb_tc_select_group = QtWidgets.QLabel(self.bc_main_testcase_main_info_subContainer)
        self.lb_tc_select_group.setObjectName("lb_tc_select_group")
        self.horizontalLayout_21.addWidget(self.lb_tc_select_group)
        self.verticalLayout_62.addWidget(self.bc_main_testcase_main_info_subContainer, 0, QtCore.Qt.AlignLeft)
        self.verticalLayout_61.addWidget(self.bc_main_testcase_main_info_container)
        self.verticalLayout_59.addWidget(self.bc_main_testcase_title_container)
        self.bc_main_testcase_main_container = QtWidgets.QWidget(self.bc_main_testcase_mid_container)
        self.bc_main_testcase_main_container.setObjectName("bc_main_testcase_main_container")
        self.verticalLayout_63 = QtWidgets.QVBoxLayout(self.bc_main_testcase_main_container)
        self.verticalLayout_63.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_63.setSpacing(20)
        self.verticalLayout_63.setObjectName("verticalLayout_63")
        self.bc_main_testcase_main_sArea = QtWidgets.QScrollArea(self.bc_main_testcase_main_container)
        self.bc_main_testcase_main_sArea.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.bc_main_testcase_main_sArea.setWidgetResizable(True)
        self.bc_main_testcase_main_sArea.setObjectName("bc_main_testcase_main_sArea")
        self.bc_main_testcase_main_sAreaContainer = QtWidgets.QWidget()
        self.bc_main_testcase_main_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 763, 329))
        self.bc_main_testcase_main_sAreaContainer.setObjectName("bc_main_testcase_main_sAreaContainer")
        self.verticalLayout_60 = QtWidgets.QVBoxLayout(self.bc_main_testcase_main_sAreaContainer)
        self.verticalLayout_60.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_60.setSpacing(0)
        self.verticalLayout_60.setObjectName("verticalLayout_60")
        self.lb_testcase_info = QtWidgets.QLabel(self.bc_main_testcase_main_sAreaContainer)
        self.lb_testcase_info.setAlignment(QtCore.Qt.AlignCenter)
        self.lb_testcase_info.setWordWrap(True)
        self.lb_testcase_info.setObjectName("lb_testcase_info")
        self.verticalLayout_60.addWidget(self.lb_testcase_info, 0, QtCore.Qt.AlignTop)
        self.bc_main_testcase_main_content = QtWidgets.QWidget(self.bc_main_testcase_main_sAreaContainer)
        self.bc_main_testcase_main_content.setMinimumSize(QtCore.QSize(0, 0))
        self.bc_main_testcase_main_content.setObjectName("bc_main_testcase_main_content")
        self.verticalLayout_64 = QtWidgets.QVBoxLayout(self.bc_main_testcase_main_content)
        self.verticalLayout_64.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_64.setSpacing(15)
        self.verticalLayout_64.setObjectName("verticalLayout_64")
        self.verticalLayout_60.addWidget(self.bc_main_testcase_main_content, 0, QtCore.Qt.AlignTop)
        self.bc_main_testcase_main_sArea.setWidget(self.bc_main_testcase_main_sAreaContainer)
        self.verticalLayout_63.addWidget(self.bc_main_testcase_main_sArea)
        self.verticalLayout_59.addWidget(self.bc_main_testcase_main_container)
        self.verticalLayout_57.addWidget(self.bc_main_testcase_mid_container)
        self.verticalLayout_35.addWidget(self.bc_main_testcase_subContainer)
        self.verticalLayout_21.addWidget(self.bc_main_testcase_container)
        self.swget_main.addWidget(self.bc_main_testcase_page)
        self.bc_main_algorithm_page = QtWidgets.QWidget()
        self.bc_main_algorithm_page.setObjectName("bc_main_algorithm_page")
        self.verticalLayout_22 = QtWidgets.QVBoxLayout(self.bc_main_algorithm_page)
        self.verticalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_22.setSpacing(0)
        self.verticalLayout_22.setObjectName("verticalLayout_22")
        self.bc_main_algorithm_container = QtWidgets.QWidget(self.bc_main_algorithm_page)
        self.bc_main_algorithm_container.setObjectName("bc_main_algorithm_container")
        self.verticalLayout_34 = QtWidgets.QVBoxLayout(self.bc_main_algorithm_container)
        self.verticalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_34.setSpacing(0)
        self.verticalLayout_34.setObjectName("verticalLayout_34")
        self.bc_main_algorithm_subContainer = QtWidgets.QWidget(self.bc_main_algorithm_container)
        self.bc_main_algorithm_subContainer.setObjectName("bc_main_algorithm_subContainer")
        self.verticalLayout_65 = QtWidgets.QVBoxLayout(self.bc_main_algorithm_subContainer)
        self.verticalLayout_65.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_65.setSpacing(0)
        self.verticalLayout_65.setObjectName("verticalLayout_65")
        self.bc_main_algorithm_top_container = QtWidgets.QWidget(self.bc_main_algorithm_subContainer)
        self.bc_main_algorithm_top_container.setObjectName("bc_main_algorithm_top_container")
        self.verticalLayout_67 = QtWidgets.QVBoxLayout(self.bc_main_algorithm_top_container)
        self.verticalLayout_67.setContentsMargins(10, 15, 10, 25)
        self.verticalLayout_67.setSpacing(0)
        self.verticalLayout_67.setObjectName("verticalLayout_67")
        self.lb_al_title = QtWidgets.QLabel(self.bc_main_algorithm_top_container)
        self.lb_al_title.setObjectName("lb_al_title")
        self.verticalLayout_67.addWidget(self.lb_al_title)
        self.verticalLayout_65.addWidget(self.bc_main_algorithm_top_container, 0, QtCore.Qt.AlignHCenter)
        self.bc_main_algorithm_mid_container = QtWidgets.QWidget(self.bc_main_algorithm_subContainer)
        self.bc_main_algorithm_mid_container.setObjectName("bc_main_algorithm_mid_container")
        self.verticalLayout_66 = QtWidgets.QVBoxLayout(self.bc_main_algorithm_mid_container)
        self.verticalLayout_66.setContentsMargins(10, 10, 10, 15)
        self.verticalLayout_66.setSpacing(0)
        self.verticalLayout_66.setObjectName("verticalLayout_66")
        self.bc_main_algorithm_mid_subContainer = QtWidgets.QWidget(self.bc_main_algorithm_mid_container)
        self.bc_main_algorithm_mid_subContainer.setObjectName("bc_main_algorithm_mid_subContainer")
        self.verticalLayout_69 = QtWidgets.QVBoxLayout(self.bc_main_algorithm_mid_subContainer)
        self.verticalLayout_69.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_69.setSpacing(25)
        self.verticalLayout_69.setObjectName("verticalLayout_69")
        self.pte_al_input = QtWidgets.QPlainTextEdit(self.bc_main_algorithm_mid_subContainer)
        self.pte_al_input.setMinimumSize(QtCore.QSize(0, 150))
        self.pte_al_input.setObjectName("pte_al_input")
        self.verticalLayout_69.addWidget(self.pte_al_input)
        self.pte_al_output = QtWidgets.QPlainTextEdit(self.bc_main_algorithm_mid_subContainer)
        self.pte_al_output.setMinimumSize(QtCore.QSize(0, 50))
        self.pte_al_output.setObjectName("pte_al_output")
        self.verticalLayout_69.addWidget(self.pte_al_output)
        self.verticalLayout_66.addWidget(self.bc_main_algorithm_mid_subContainer)
        self.verticalLayout_65.addWidget(self.bc_main_algorithm_mid_container)
        self.bc_main_algorithm_bot_container = QtWidgets.QWidget(self.bc_main_algorithm_subContainer)
        self.bc_main_algorithm_bot_container.setObjectName("bc_main_algorithm_bot_container")
        self.verticalLayout_68 = QtWidgets.QVBoxLayout(self.bc_main_algorithm_bot_container)
        self.verticalLayout_68.setContentsMargins(10, 15, 10, 15)
        self.verticalLayout_68.setSpacing(0)
        self.verticalLayout_68.setObjectName("verticalLayout_68")
        self.bc_main_algorithm_bot_subContainer = QtWidgets.QWidget(self.bc_main_algorithm_bot_container)
        self.bc_main_algorithm_bot_subContainer.setObjectName("bc_main_algorithm_bot_subContainer")
        self.horizontalLayout_26 = QtWidgets.QHBoxLayout(self.bc_main_algorithm_bot_subContainer)
        self.horizontalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_26.setSpacing(15)
        self.horizontalLayout_26.setObjectName("horizontalLayout_26")
        self.btn_al_analyze = QtWidgets.QPushButton(self.bc_main_algorithm_bot_subContainer)
        icon16 = QtGui.QIcon()
        icon16.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark play.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_al_analyze.setIcon(icon16)
        self.btn_al_analyze.setIconSize(QtCore.QSize(24, 24))
        self.btn_al_analyze.setObjectName("btn_al_analyze")
        self.horizontalLayout_26.addWidget(self.btn_al_analyze)
        self.btn_al_clear = QtWidgets.QPushButton(self.bc_main_algorithm_bot_subContainer)
        icon17 = QtGui.QIcon()
        icon17.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark delete.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_al_clear.setIcon(icon17)
        self.btn_al_clear.setIconSize(QtCore.QSize(24, 24))
        self.btn_al_clear.setObjectName("btn_al_clear")
        self.horizontalLayout_26.addWidget(self.btn_al_clear)
        self.btn_al_save = QtWidgets.QPushButton(self.bc_main_algorithm_bot_subContainer)
        self.btn_al_save.setIcon(icon12)
        self.btn_al_save.setIconSize(QtCore.QSize(24, 24))
        self.btn_al_save.setObjectName("btn_al_save")
        self.horizontalLayout_26.addWidget(self.btn_al_save)
        self.btn_al_history = QtWidgets.QPushButton(self.bc_main_algorithm_bot_subContainer)
        icon18 = QtGui.QIcon()
        icon18.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark upload.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_al_history.setIcon(icon18)
        self.btn_al_history.setIconSize(QtCore.QSize(24, 24))
        self.btn_al_history.setObjectName("btn_al_history")
        self.horizontalLayout_26.addWidget(self.btn_al_history)
        self.verticalLayout_68.addWidget(self.bc_main_algorithm_bot_subContainer)
        self.verticalLayout_65.addWidget(self.bc_main_algorithm_bot_container)
        self.verticalLayout_34.addWidget(self.bc_main_algorithm_subContainer)
        self.verticalLayout_22.addWidget(self.bc_main_algorithm_container)
        self.swget_main.addWidget(self.bc_main_algorithm_page)
        self.verticalLayout_18.addWidget(self.swget_main)
        self.verticalLayout_13.addWidget(self.body_content_main_frame)
        self.body_content_main_reference_frame = QtWidgets.QWidget(self.body_content_main_subContainer)
        self.body_content_main_reference_frame.setObjectName("body_content_main_reference_frame")
        self.horizontalLayout_9 = QtWidgets.QHBoxLayout(self.body_content_main_reference_frame)
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName("horizontalLayout_9")
        self.lb_cm_manual = QtWidgets.QLabel(self.body_content_main_reference_frame)
        self.lb_cm_manual.setObjectName("lb_cm_manual")
        self.horizontalLayout_9.addWidget(self.lb_cm_manual)
        self.btn_cm_manual = QtWidgets.QPushButton(self.body_content_main_reference_frame)
        self.btn_cm_manual.setIconSize(QtCore.QSize(24, 24))
        self.btn_cm_manual.setObjectName("btn_cm_manual")
        self.horizontalLayout_9.addWidget(self.btn_cm_manual)
        self.verticalLayout_13.addWidget(self.body_content_main_reference_frame, 0, QtCore.Qt.AlignHCenter)
        self.horizontalLayout_8.addWidget(self.body_content_main_subContainer)
        self.horizontalLayout_7.addWidget(self.body_content_main_container)
        self.area_aside1 = QtWidgets.QWidget(self.body_content_subContainer)
        self.area_aside1.setMinimumSize(QtCore.QSize(350, 0))
        self.area_aside1.setMaximumSize(QtCore.QSize(350, 16777215))
        self.area_aside1.setObjectName("area_aside1")
        self.verticalLayout_15 = QtWidgets.QVBoxLayout(self.area_aside1)
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName("verticalLayout_15")
        self.body_content_aside1_top_container = QtWidgets.QWidget(self.area_aside1)
        self.body_content_aside1_top_container.setObjectName("body_content_aside1_top_container")
        self.horizontalLayout_10 = QtWidgets.QHBoxLayout(self.body_content_aside1_top_container)
        self.horizontalLayout_10.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_10.setSpacing(10)
        self.horizontalLayout_10.setObjectName("horizontalLayout_10")
        self.body_content_aside1_top_frame = QtWidgets.QFrame(self.body_content_aside1_top_container)
        self.body_content_aside1_top_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_content_aside1_top_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_content_aside1_top_frame.setObjectName("body_content_aside1_top_frame")
        self.horizontalLayout_13 = QtWidgets.QHBoxLayout(self.body_content_aside1_top_frame)
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_13.setSpacing(6)
        self.horizontalLayout_13.setObjectName("horizontalLayout_13")
        self.lb_as1_icon = QtWidgets.QLabel(self.body_content_aside1_top_frame)
        self.lb_as1_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_as1_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_as1_icon.setText("")
        self.lb_as1_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark folder.svg"))
        self.lb_as1_icon.setObjectName("lb_as1_icon")
        self.horizontalLayout_13.addWidget(self.lb_as1_icon, 0, QtCore.Qt.AlignLeft)
        self.lb_as1_title = QtWidgets.QLabel(self.body_content_aside1_top_frame)
        self.lb_as1_title.setObjectName("lb_as1_title")
        self.horizontalLayout_13.addWidget(self.lb_as1_title)
        self.horizontalLayout_10.addWidget(self.body_content_aside1_top_frame, 0, QtCore.Qt.AlignLeft)
        self.btn_as1_close = QtWidgets.QPushButton(self.body_content_aside1_top_container)
        self.btn_as1_close.setText("")
        icon19 = QtGui.QIcon()
        icon19.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark x.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as1_close.setIcon(icon19)
        self.btn_as1_close.setIconSize(QtCore.QSize(24, 24))
        self.btn_as1_close.setObjectName("btn_as1_close")
        self.horizontalLayout_10.addWidget(self.btn_as1_close, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_15.addWidget(self.body_content_aside1_top_container)
        self.body_content_aside1_mid_container = QtWidgets.QWidget(self.area_aside1)
        self.body_content_aside1_mid_container.setObjectName("body_content_aside1_mid_container")
        self.verticalLayout_17 = QtWidgets.QVBoxLayout(self.body_content_aside1_mid_container)
        self.verticalLayout_17.setContentsMargins(20, 20, 20, 20)
        self.verticalLayout_17.setSpacing(20)
        self.verticalLayout_17.setObjectName("verticalLayout_17")
        self.swget_aside1 = QtWidgets.QStackedWidget(self.body_content_aside1_mid_container)
        self.swget_aside1.setObjectName("swget_aside1")
        self.bc_aside1_groups_page = QtWidgets.QWidget()
        self.bc_aside1_groups_page.setObjectName("bc_aside1_groups_page")
        self.verticalLayout_23 = QtWidgets.QVBoxLayout(self.bc_aside1_groups_page)
        self.verticalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_23.setSpacing(0)
        self.verticalLayout_23.setObjectName("verticalLayout_23")
        self.bc_aside1_groups_container = QtWidgets.QWidget(self.bc_aside1_groups_page)
        self.bc_aside1_groups_container.setObjectName("bc_aside1_groups_container")
        self.verticalLayout_74 = QtWidgets.QVBoxLayout(self.bc_aside1_groups_container)
        self.verticalLayout_74.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_74.setSpacing(0)
        self.verticalLayout_74.setObjectName("verticalLayout_74")
        self.bc_aside1_groups_subContainer = QtWidgets.QWidget(self.bc_aside1_groups_container)
        self.bc_aside1_groups_subContainer.setObjectName("bc_aside1_groups_subContainer")
        self.verticalLayout_75 = QtWidgets.QVBoxLayout(self.bc_aside1_groups_subContainer)
        self.verticalLayout_75.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_75.setSpacing(25)
        self.verticalLayout_75.setObjectName("verticalLayout_75")
        self.bc_aside1_groups_top_container = QtWidgets.QWidget(self.bc_aside1_groups_subContainer)
        self.bc_aside1_groups_top_container.setObjectName("bc_aside1_groups_top_container")
        self.verticalLayout_82 = QtWidgets.QVBoxLayout(self.bc_aside1_groups_top_container)
        self.verticalLayout_82.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_82.setSpacing(0)
        self.verticalLayout_82.setObjectName("verticalLayout_82")
        self.lb_as1_gr_title = QtWidgets.QLabel(self.bc_aside1_groups_top_container)
        self.lb_as1_gr_title.setObjectName("lb_as1_gr_title")
        self.verticalLayout_82.addWidget(self.lb_as1_gr_title)
        self.verticalLayout_75.addWidget(self.bc_aside1_groups_top_container)
        self.bc_aside1_groups_mid_container = QtWidgets.QWidget(self.bc_aside1_groups_subContainer)
        self.bc_aside1_groups_mid_container.setObjectName("bc_aside1_groups_mid_container")
        self.verticalLayout_81 = QtWidgets.QVBoxLayout(self.bc_aside1_groups_mid_container)
        self.verticalLayout_81.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_81.setSpacing(0)
        self.verticalLayout_81.setObjectName("verticalLayout_81")
        self.lb_as1_gr_name = QtWidgets.QLineEdit(self.bc_aside1_groups_mid_container)
        self.lb_as1_gr_name.setMaxLength(50)
        self.lb_as1_gr_name.setObjectName("lb_as1_gr_name")
        self.verticalLayout_81.addWidget(self.lb_as1_gr_name)
        self.verticalLayout_75.addWidget(self.bc_aside1_groups_mid_container)
        self.bc_aside1_groups_bot_container = QtWidgets.QWidget(self.bc_aside1_groups_subContainer)
        self.bc_aside1_groups_bot_container.setObjectName("bc_aside1_groups_bot_container")
        self.verticalLayout_80 = QtWidgets.QVBoxLayout(self.bc_aside1_groups_bot_container)
        self.verticalLayout_80.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_80.setSpacing(0)
        self.verticalLayout_80.setObjectName("verticalLayout_80")
        self.lb_as1_gr_text = QtWidgets.QLabel(self.bc_aside1_groups_bot_container)
        self.lb_as1_gr_text.setWordWrap(True)
        self.lb_as1_gr_text.setObjectName("lb_as1_gr_text")
        self.verticalLayout_80.addWidget(self.lb_as1_gr_text)
        self.verticalLayout_75.addWidget(self.bc_aside1_groups_bot_container)
        self.verticalLayout_74.addWidget(self.bc_aside1_groups_subContainer, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_23.addWidget(self.bc_aside1_groups_container)
        self.swget_aside1.addWidget(self.bc_aside1_groups_page)
        self.bc_aside1_testcase_page = QtWidgets.QWidget()
        self.bc_aside1_testcase_page.setObjectName("bc_aside1_testcase_page")
        self.verticalLayout_24 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_page)
        self.verticalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_24.setSpacing(0)
        self.verticalLayout_24.setObjectName("verticalLayout_24")
        self.bc_aside1_testcase_container = QtWidgets.QWidget(self.bc_aside1_testcase_page)
        self.bc_aside1_testcase_container.setObjectName("bc_aside1_testcase_container")
        self.verticalLayout_73 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_container)
        self.verticalLayout_73.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_73.setSpacing(0)
        self.verticalLayout_73.setObjectName("verticalLayout_73")
        self.bc_aside1_testcase_subContainer = QtWidgets.QWidget(self.bc_aside1_testcase_container)
        self.bc_aside1_testcase_subContainer.setObjectName("bc_aside1_testcase_subContainer")
        self.verticalLayout_76 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_subContainer)
        self.verticalLayout_76.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_76.setSpacing(25)
        self.verticalLayout_76.setObjectName("verticalLayout_76")
        self.bc_aside1_testcase_top_container = QtWidgets.QWidget(self.bc_aside1_testcase_subContainer)
        self.bc_aside1_testcase_top_container.setObjectName("bc_aside1_testcase_top_container")
        self.verticalLayout_83 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_top_container)
        self.verticalLayout_83.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_83.setSpacing(0)
        self.verticalLayout_83.setObjectName("verticalLayout_83")
        self.lb_as1_tc_title = QtWidgets.QLabel(self.bc_aside1_testcase_top_container)
        self.lb_as1_tc_title.setWordWrap(True)
        self.lb_as1_tc_title.setObjectName("lb_as1_tc_title")
        self.verticalLayout_83.addWidget(self.lb_as1_tc_title)
        self.verticalLayout_76.addWidget(self.bc_aside1_testcase_top_container)
        self.bc_aside1_testcase_mid_container = QtWidgets.QWidget(self.bc_aside1_testcase_subContainer)
        self.bc_aside1_testcase_mid_container.setObjectName("bc_aside1_testcase_mid_container")
        self.verticalLayout_84 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_mid_container)
        self.verticalLayout_84.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_84.setSpacing(0)
        self.verticalLayout_84.setObjectName("verticalLayout_84")
        self.bc_aside1_testcase_sArea = QtWidgets.QScrollArea(self.bc_aside1_testcase_mid_container)
        self.bc_aside1_testcase_sArea.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.bc_aside1_testcase_sArea.setWidgetResizable(True)
        self.bc_aside1_testcase_sArea.setObjectName("bc_aside1_testcase_sArea")
        self.bc_aside1_testcase_sAreaContainer = QtWidgets.QWidget()
        self.bc_aside1_testcase_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 202, 841))
        self.bc_aside1_testcase_sAreaContainer.setObjectName("bc_aside1_testcase_sAreaContainer")
        self.verticalLayout_85 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_sAreaContainer)
        self.verticalLayout_85.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_85.setSpacing(0)
        self.verticalLayout_85.setObjectName("verticalLayout_85")
        self.bc_aside1_testcase_content = QtWidgets.QWidget(self.bc_aside1_testcase_sAreaContainer)
        self.bc_aside1_testcase_content.setObjectName("bc_aside1_testcase_content")
        self.verticalLayout_86 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_content)
        self.verticalLayout_86.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_86.setSpacing(10)
        self.verticalLayout_86.setObjectName("verticalLayout_86")
        self.bc_aside1_testcase_1_target_container = QtWidgets.QFrame(self.bc_aside1_testcase_content)
        self.bc_aside1_testcase_1_target_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_1_target_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_1_target_container.setObjectName("bc_aside1_testcase_1_target_container")
        self.verticalLayout_87 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_1_target_container)
        self.verticalLayout_87.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_87.setSpacing(5)
        self.verticalLayout_87.setObjectName("verticalLayout_87")
        self.lb_as1_tc_target = QtWidgets.QLabel(self.bc_aside1_testcase_1_target_container)
        self.lb_as1_tc_target.setObjectName("lb_as1_tc_target")
        self.verticalLayout_87.addWidget(self.lb_as1_tc_target)
        self.pte_as1_tc_target = QtWidgets.QPlainTextEdit(self.bc_aside1_testcase_1_target_container)
        self.pte_as1_tc_target.setObjectName("pte_as1_tc_target")
        self.verticalLayout_87.addWidget(self.pte_as1_tc_target)
        self.verticalLayout_86.addWidget(self.bc_aside1_testcase_1_target_container)
        self.bc_aside1_testcase_2_precondition_container = QtWidgets.QFrame(self.bc_aside1_testcase_content)
        self.bc_aside1_testcase_2_precondition_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_2_precondition_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_2_precondition_container.setObjectName("bc_aside1_testcase_2_precondition_container")
        self.verticalLayout_91 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_2_precondition_container)
        self.verticalLayout_91.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_91.setSpacing(5)
        self.verticalLayout_91.setObjectName("verticalLayout_91")
        self.lb_as1_tc_prescondition = QtWidgets.QLabel(self.bc_aside1_testcase_2_precondition_container)
        self.lb_as1_tc_prescondition.setObjectName("lb_as1_tc_prescondition")
        self.verticalLayout_91.addWidget(self.lb_as1_tc_prescondition)
        self.pte_as1_tc_precondition = QtWidgets.QPlainTextEdit(self.bc_aside1_testcase_2_precondition_container)
        self.pte_as1_tc_precondition.setObjectName("pte_as1_tc_precondition")
        self.verticalLayout_91.addWidget(self.pte_as1_tc_precondition)
        self.verticalLayout_86.addWidget(self.bc_aside1_testcase_2_precondition_container)
        self.bc_aside1_testcase_3_steps_container = QtWidgets.QFrame(self.bc_aside1_testcase_content)
        self.bc_aside1_testcase_3_steps_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_3_steps_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_3_steps_container.setObjectName("bc_aside1_testcase_3_steps_container")
        self.verticalLayout_88 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_3_steps_container)
        self.verticalLayout_88.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_88.setSpacing(5)
        self.verticalLayout_88.setObjectName("verticalLayout_88")
        self.lb_as1_tc_steps = QtWidgets.QLabel(self.bc_aside1_testcase_3_steps_container)
        self.lb_as1_tc_steps.setObjectName("lb_as1_tc_steps")
        self.verticalLayout_88.addWidget(self.lb_as1_tc_steps)
        self.pte_as1_tc_steps = QtWidgets.QPlainTextEdit(self.bc_aside1_testcase_3_steps_container)
        self.pte_as1_tc_steps.setObjectName("pte_as1_tc_steps")
        self.verticalLayout_88.addWidget(self.pte_as1_tc_steps)
        self.verticalLayout_86.addWidget(self.bc_aside1_testcase_3_steps_container)
        self.bc_aside1_testcase_4_expectedResult_container = QtWidgets.QFrame(self.bc_aside1_testcase_content)
        self.bc_aside1_testcase_4_expectedResult_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_4_expectedResult_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_4_expectedResult_container.setObjectName("bc_aside1_testcase_4_expectedResult_container")
        self.verticalLayout_92 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_4_expectedResult_container)
        self.verticalLayout_92.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_92.setSpacing(5)
        self.verticalLayout_92.setObjectName("verticalLayout_92")
        self.lb_as1_tc_expRes = QtWidgets.QLabel(self.bc_aside1_testcase_4_expectedResult_container)
        self.lb_as1_tc_expRes.setObjectName("lb_as1_tc_expRes")
        self.verticalLayout_92.addWidget(self.lb_as1_tc_expRes)
        self.pte_as1_tc_expRes = QtWidgets.QPlainTextEdit(self.bc_aside1_testcase_4_expectedResult_container)
        self.pte_as1_tc_expRes.setObjectName("pte_as1_tc_expRes")
        self.verticalLayout_92.addWidget(self.pte_as1_tc_expRes)
        self.verticalLayout_86.addWidget(self.bc_aside1_testcase_4_expectedResult_container)
        self.bc_aside1_testcase_5_actualResult_container = QtWidgets.QFrame(self.bc_aside1_testcase_content)
        self.bc_aside1_testcase_5_actualResult_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_5_actualResult_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_5_actualResult_container.setObjectName("bc_aside1_testcase_5_actualResult_container")
        self.verticalLayout_89 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_5_actualResult_container)
        self.verticalLayout_89.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_89.setSpacing(5)
        self.verticalLayout_89.setObjectName("verticalLayout_89")
        self.lb_as1_tc_actRes = QtWidgets.QLabel(self.bc_aside1_testcase_5_actualResult_container)
        self.lb_as1_tc_actRes.setObjectName("lb_as1_tc_actRes")
        self.verticalLayout_89.addWidget(self.lb_as1_tc_actRes)
        self.pte_as1_tc_actRes = QtWidgets.QPlainTextEdit(self.bc_aside1_testcase_5_actualResult_container)
        self.pte_as1_tc_actRes.setObjectName("pte_as1_tc_actRes")
        self.verticalLayout_89.addWidget(self.pte_as1_tc_actRes)
        self.bc_aside1_testcase_5_actualResult_image_frame = QtWidgets.QFrame(self.bc_aside1_testcase_5_actualResult_container)
        self.bc_aside1_testcase_5_actualResult_image_frame.setMinimumSize(QtCore.QSize(0, 50))
        self.bc_aside1_testcase_5_actualResult_image_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_5_actualResult_image_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_5_actualResult_image_frame.setObjectName("bc_aside1_testcase_5_actualResult_image_frame")
        self.horizontalLayout_27 = QtWidgets.QHBoxLayout(self.bc_aside1_testcase_5_actualResult_image_frame)
        self.horizontalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_27.setSpacing(0)
        self.horizontalLayout_27.setObjectName("horizontalLayout_27")
        self.bc_aside1_testcase_5_actualResult_image_title = QtWidgets.QFrame(self.bc_aside1_testcase_5_actualResult_image_frame)
        self.bc_aside1_testcase_5_actualResult_image_title.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_5_actualResult_image_title.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_5_actualResult_image_title.setObjectName("bc_aside1_testcase_5_actualResult_image_title")
        self.verticalLayout_93 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_5_actualResult_image_title)
        self.verticalLayout_93.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_93.setSpacing(0)
        self.verticalLayout_93.setObjectName("verticalLayout_93")
        self.lb_as1_tc_actRes_title = QtWidgets.QLabel(self.bc_aside1_testcase_5_actualResult_image_title)
        self.lb_as1_tc_actRes_title.setObjectName("lb_as1_tc_actRes_title")
        self.verticalLayout_93.addWidget(self.lb_as1_tc_actRes_title)
        self.horizontalLayout_27.addWidget(self.bc_aside1_testcase_5_actualResult_image_title)
        self.bc_aside1_testcase_5_actualResult_image_btnGroup = QtWidgets.QFrame(self.bc_aside1_testcase_5_actualResult_image_frame)
        self.bc_aside1_testcase_5_actualResult_image_btnGroup.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_5_actualResult_image_btnGroup.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_5_actualResult_image_btnGroup.setObjectName("bc_aside1_testcase_5_actualResult_image_btnGroup")
        self.horizontalLayout_28 = QtWidgets.QHBoxLayout(self.bc_aside1_testcase_5_actualResult_image_btnGroup)
        self.horizontalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_28.setSpacing(0)
        self.horizontalLayout_28.setObjectName("horizontalLayout_28")
        self.btn_as1_tc_actRes_image = QtWidgets.QPushButton(self.bc_aside1_testcase_5_actualResult_image_btnGroup)
        self.btn_as1_tc_actRes_image.setText("")
        icon20 = QtGui.QIcon()
        icon20.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark image.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as1_tc_actRes_image.setIcon(icon20)
        self.btn_as1_tc_actRes_image.setIconSize(QtCore.QSize(24, 24))
        self.btn_as1_tc_actRes_image.setObjectName("btn_as1_tc_actRes_image")
        self.horizontalLayout_28.addWidget(self.btn_as1_tc_actRes_image)
        self.btn_as1_tc_actRes_close = QtWidgets.QPushButton(self.bc_aside1_testcase_5_actualResult_image_btnGroup)
        self.btn_as1_tc_actRes_close.setText("")
        self.btn_as1_tc_actRes_close.setIcon(icon19)
        self.btn_as1_tc_actRes_close.setIconSize(QtCore.QSize(24, 24))
        self.btn_as1_tc_actRes_close.setObjectName("btn_as1_tc_actRes_close")
        self.horizontalLayout_28.addWidget(self.btn_as1_tc_actRes_close)
        self.horizontalLayout_27.addWidget(self.bc_aside1_testcase_5_actualResult_image_btnGroup, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_89.addWidget(self.bc_aside1_testcase_5_actualResult_image_frame)
        self.verticalLayout_86.addWidget(self.bc_aside1_testcase_5_actualResult_container)
        self.bc_aside1_testcase_6_status_container = QtWidgets.QFrame(self.bc_aside1_testcase_content)
        self.bc_aside1_testcase_6_status_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_testcase_6_status_container.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_testcase_6_status_container.setObjectName("bc_aside1_testcase_6_status_container")
        self.verticalLayout_90 = QtWidgets.QVBoxLayout(self.bc_aside1_testcase_6_status_container)
        self.verticalLayout_90.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_90.setSpacing(5)
        self.verticalLayout_90.setObjectName("verticalLayout_90")
        self.lb_as1_tc_status = QtWidgets.QLabel(self.bc_aside1_testcase_6_status_container)
        self.lb_as1_tc_status.setObjectName("lb_as1_tc_status")
        self.verticalLayout_90.addWidget(self.lb_as1_tc_status)
        self.cbox_as1_tc_status = QtWidgets.QComboBox(self.bc_aside1_testcase_6_status_container)
        self.cbox_as1_tc_status.setObjectName("cbox_as1_tc_status")
        icon21 = QtGui.QIcon()
        icon21.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark check.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.cbox_as1_tc_status.addItem(icon21, "")
        self.cbox_as1_tc_status.addItem(icon19, "")
        self.verticalLayout_90.addWidget(self.cbox_as1_tc_status)
        self.verticalLayout_86.addWidget(self.bc_aside1_testcase_6_status_container)
        self.verticalLayout_85.addWidget(self.bc_aside1_testcase_content)
        self.bc_aside1_testcase_sArea.setWidget(self.bc_aside1_testcase_sAreaContainer)
        self.verticalLayout_84.addWidget(self.bc_aside1_testcase_sArea)
        self.verticalLayout_76.addWidget(self.bc_aside1_testcase_mid_container)
        self.verticalLayout_73.addWidget(self.bc_aside1_testcase_subContainer)
        self.verticalLayout_24.addWidget(self.bc_aside1_testcase_container)
        self.swget_aside1.addWidget(self.bc_aside1_testcase_page)
        self.bc_aside1_apanel_page = QtWidgets.QWidget()
        self.bc_aside1_apanel_page.setObjectName("bc_aside1_apanel_page")
        self.verticalLayout_25 = QtWidgets.QVBoxLayout(self.bc_aside1_apanel_page)
        self.verticalLayout_25.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_25.setSpacing(0)
        self.verticalLayout_25.setObjectName("verticalLayout_25")
        self.bc_aside1_apanel_container = QtWidgets.QWidget(self.bc_aside1_apanel_page)
        self.bc_aside1_apanel_container.setObjectName("bc_aside1_apanel_container")
        self.verticalLayout_72 = QtWidgets.QVBoxLayout(self.bc_aside1_apanel_container)
        self.verticalLayout_72.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_72.setSpacing(0)
        self.verticalLayout_72.setObjectName("verticalLayout_72")
        self.bc_aside1_apanel_subContainer = QtWidgets.QWidget(self.bc_aside1_apanel_container)
        self.bc_aside1_apanel_subContainer.setObjectName("bc_aside1_apanel_subContainer")
        self.verticalLayout_77 = QtWidgets.QVBoxLayout(self.bc_aside1_apanel_subContainer)
        self.verticalLayout_77.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_77.setSpacing(25)
        self.verticalLayout_77.setObjectName("verticalLayout_77")
        self.bc_aside1_apanel_top_container = QtWidgets.QWidget(self.bc_aside1_apanel_subContainer)
        self.bc_aside1_apanel_top_container.setObjectName("bc_aside1_apanel_top_container")
        self.verticalLayout_94 = QtWidgets.QVBoxLayout(self.bc_aside1_apanel_top_container)
        self.verticalLayout_94.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_94.setSpacing(0)
        self.verticalLayout_94.setObjectName("verticalLayout_94")
        self.lb_as1_ap_title = QtWidgets.QLabel(self.bc_aside1_apanel_top_container)
        self.lb_as1_ap_title.setWordWrap(True)
        self.lb_as1_ap_title.setObjectName("lb_as1_ap_title")
        self.verticalLayout_94.addWidget(self.lb_as1_ap_title)
        self.verticalLayout_77.addWidget(self.bc_aside1_apanel_top_container)
        self.bc_aside1_apanel_mid_container = QtWidgets.QWidget(self.bc_aside1_apanel_subContainer)
        self.bc_aside1_apanel_mid_container.setObjectName("bc_aside1_apanel_mid_container")
        self.verticalLayout_95 = QtWidgets.QVBoxLayout(self.bc_aside1_apanel_mid_container)
        self.verticalLayout_95.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_95.setSpacing(0)
        self.verticalLayout_95.setObjectName("verticalLayout_95")
        self.le_as1_ap_name = QtWidgets.QLineEdit(self.bc_aside1_apanel_mid_container)
        self.le_as1_ap_name.setMaxLength(50)
        self.le_as1_ap_name.setObjectName("le_as1_ap_name")
        self.verticalLayout_95.addWidget(self.le_as1_ap_name)
        self.verticalLayout_77.addWidget(self.bc_aside1_apanel_mid_container)
        self.bc_aside1_apanel_bot_container = QtWidgets.QWidget(self.bc_aside1_apanel_subContainer)
        self.bc_aside1_apanel_bot_container.setObjectName("bc_aside1_apanel_bot_container")
        self.verticalLayout_96 = QtWidgets.QVBoxLayout(self.bc_aside1_apanel_bot_container)
        self.verticalLayout_96.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_96.setSpacing(0)
        self.verticalLayout_96.setObjectName("verticalLayout_96")
        self.lb_as1_ap_text = QtWidgets.QLabel(self.bc_aside1_apanel_bot_container)
        self.lb_as1_ap_text.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.lb_as1_ap_text.setWordWrap(True)
        self.lb_as1_ap_text.setObjectName("lb_as1_ap_text")
        self.verticalLayout_96.addWidget(self.lb_as1_ap_text)
        self.verticalLayout_77.addWidget(self.bc_aside1_apanel_bot_container)
        self.verticalLayout_72.addWidget(self.bc_aside1_apanel_subContainer, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_25.addWidget(self.bc_aside1_apanel_container)
        self.swget_aside1.addWidget(self.bc_aside1_apanel_page)
        self.bc_aside1_profile_page = QtWidgets.QWidget()
        self.bc_aside1_profile_page.setObjectName("bc_aside1_profile_page")
        self.verticalLayout_26 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_page)
        self.verticalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_26.setSpacing(0)
        self.verticalLayout_26.setObjectName("verticalLayout_26")
        self.bc_aside1_profile_container = QtWidgets.QWidget(self.bc_aside1_profile_page)
        self.bc_aside1_profile_container.setObjectName("bc_aside1_profile_container")
        self.verticalLayout_71 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_container)
        self.verticalLayout_71.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_71.setSpacing(0)
        self.verticalLayout_71.setObjectName("verticalLayout_71")
        self.bc_aside1_profile_subContainer = QtWidgets.QWidget(self.bc_aside1_profile_container)
        self.bc_aside1_profile_subContainer.setObjectName("bc_aside1_profile_subContainer")
        self.verticalLayout_78 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_subContainer)
        self.verticalLayout_78.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_78.setSpacing(25)
        self.verticalLayout_78.setObjectName("verticalLayout_78")
        self.bc_aside1_profile_sArea = QtWidgets.QScrollArea(self.bc_aside1_profile_subContainer)
        self.bc_aside1_profile_sArea.setMinimumSize(QtCore.QSize(0, 0))
        self.bc_aside1_profile_sArea.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.bc_aside1_profile_sArea.setWidgetResizable(True)
        self.bc_aside1_profile_sArea.setObjectName("bc_aside1_profile_sArea")
        self.bc_aside1_profile_sAreaContainer = QtWidgets.QWidget()
        self.bc_aside1_profile_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 202, 610))
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bc_aside1_profile_sAreaContainer.sizePolicy().hasHeightForWidth())
        self.bc_aside1_profile_sAreaContainer.setSizePolicy(sizePolicy)
        self.bc_aside1_profile_sAreaContainer.setObjectName("bc_aside1_profile_sAreaContainer")
        self.verticalLayout_102 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_sAreaContainer)
        self.verticalLayout_102.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_102.setSpacing(25)
        self.verticalLayout_102.setObjectName("verticalLayout_102")
        self.bc_aside1_profile_content = QtWidgets.QWidget(self.bc_aside1_profile_sAreaContainer)
        self.bc_aside1_profile_content.setMinimumSize(QtCore.QSize(0, 0))
        self.bc_aside1_profile_content.setObjectName("bc_aside1_profile_content")
        self.verticalLayout_103 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_content)
        self.verticalLayout_103.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_103.setSpacing(25)
        self.verticalLayout_103.setObjectName("verticalLayout_103")
        self.bc_aside1_profile_top_container = QtWidgets.QWidget(self.bc_aside1_profile_content)
        self.bc_aside1_profile_top_container.setObjectName("bc_aside1_profile_top_container")
        self.verticalLayout_100 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_top_container)
        self.verticalLayout_100.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_100.setSpacing(0)
        self.verticalLayout_100.setObjectName("verticalLayout_100")
        self.lb_as1_prf_title = QtWidgets.QLabel(self.bc_aside1_profile_top_container)
        self.lb_as1_prf_title.setWordWrap(True)
        self.lb_as1_prf_title.setObjectName("lb_as1_prf_title")
        self.verticalLayout_100.addWidget(self.lb_as1_prf_title)
        self.verticalLayout_103.addWidget(self.bc_aside1_profile_top_container)
        self.bc_aside1_profile_mid_container = QtWidgets.QWidget(self.bc_aside1_profile_content)
        self.bc_aside1_profile_mid_container.setObjectName("bc_aside1_profile_mid_container")
        self.verticalLayout_99 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_mid_container)
        self.verticalLayout_99.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_99.setSpacing(10)
        self.verticalLayout_99.setObjectName("verticalLayout_99")
        self.bc_aside1_profile_name_frame = QtWidgets.QFrame(self.bc_aside1_profile_mid_container)
        self.bc_aside1_profile_name_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_profile_name_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_profile_name_frame.setObjectName("bc_aside1_profile_name_frame")
        self.verticalLayout_98 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_name_frame)
        self.verticalLayout_98.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_98.setSpacing(5)
        self.verticalLayout_98.setObjectName("verticalLayout_98")
        self.lb_as1_prf_name = QtWidgets.QLabel(self.bc_aside1_profile_name_frame)
        self.lb_as1_prf_name.setObjectName("lb_as1_prf_name")
        self.verticalLayout_98.addWidget(self.lb_as1_prf_name)
        self.le_as1_prf_name = QtWidgets.QLineEdit(self.bc_aside1_profile_name_frame)
        self.le_as1_prf_name.setMaxLength(50)
        self.le_as1_prf_name.setObjectName("le_as1_prf_name")
        self.verticalLayout_98.addWidget(self.le_as1_prf_name)
        self.verticalLayout_99.addWidget(self.bc_aside1_profile_name_frame)
        self.bc_aside1_profile_password_frame = QtWidgets.QFrame(self.bc_aside1_profile_mid_container)
        self.bc_aside1_profile_password_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside1_profile_password_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside1_profile_password_frame.setObjectName("bc_aside1_profile_password_frame")
        self.verticalLayout_97 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_password_frame)
        self.verticalLayout_97.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_97.setSpacing(5)
        self.verticalLayout_97.setObjectName("verticalLayout_97")
        self.lb_as1_prf_pass = QtWidgets.QLabel(self.bc_aside1_profile_password_frame)
        self.lb_as1_prf_pass.setObjectName("lb_as1_prf_pass")
        self.verticalLayout_97.addWidget(self.lb_as1_prf_pass)
        self.le_as1_prf_pass = QtWidgets.QLineEdit(self.bc_aside1_profile_password_frame)
        self.le_as1_prf_pass.setMaxLength(50)
        self.le_as1_prf_pass.setObjectName("le_as1_prf_pass")
        self.verticalLayout_97.addWidget(self.le_as1_prf_pass)
        self.verticalLayout_99.addWidget(self.bc_aside1_profile_password_frame)
        self.verticalLayout_103.addWidget(self.bc_aside1_profile_mid_container)
        self.bc_aside1_profile_bot_container = QtWidgets.QWidget(self.bc_aside1_profile_content)
        self.bc_aside1_profile_bot_container.setObjectName("bc_aside1_profile_bot_container")
        self.verticalLayout_101 = QtWidgets.QVBoxLayout(self.bc_aside1_profile_bot_container)
        self.verticalLayout_101.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_101.setSpacing(0)
        self.verticalLayout_101.setObjectName("verticalLayout_101")
        self.lb_as1_prf_text = QtWidgets.QLabel(self.bc_aside1_profile_bot_container)
        self.lb_as1_prf_text.setWordWrap(True)
        self.lb_as1_prf_text.setObjectName("lb_as1_prf_text")
        self.verticalLayout_101.addWidget(self.lb_as1_prf_text)
        self.verticalLayout_103.addWidget(self.bc_aside1_profile_bot_container)
        self.verticalLayout_102.addWidget(self.bc_aside1_profile_content, 0, QtCore.Qt.AlignTop)
        self.bc_aside1_profile_sArea.setWidget(self.bc_aside1_profile_sAreaContainer)
        self.verticalLayout_78.addWidget(self.bc_aside1_profile_sArea)
        self.verticalLayout_71.addWidget(self.bc_aside1_profile_subContainer)
        self.verticalLayout_26.addWidget(self.bc_aside1_profile_container)
        self.swget_aside1.addWidget(self.bc_aside1_profile_page)
        self.bc_aside1_saveAlgorithm_page = QtWidgets.QWidget()
        self.bc_aside1_saveAlgorithm_page.setObjectName("bc_aside1_saveAlgorithm_page")
        self.verticalLayout_27 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_page)
        self.verticalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_27.setSpacing(0)
        self.verticalLayout_27.setObjectName("verticalLayout_27")
        self.bc_aside1_saveAlgorithm_container = QtWidgets.QWidget(self.bc_aside1_saveAlgorithm_page)
        self.bc_aside1_saveAlgorithm_container.setObjectName("bc_aside1_saveAlgorithm_container")
        self.verticalLayout_70 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_container)
        self.verticalLayout_70.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_70.setSpacing(0)
        self.verticalLayout_70.setObjectName("verticalLayout_70")
        self.bc_aside1_saveAlgorithm_subContainer = QtWidgets.QWidget(self.bc_aside1_saveAlgorithm_container)
        self.bc_aside1_saveAlgorithm_subContainer.setObjectName("bc_aside1_saveAlgorithm_subContainer")
        self.verticalLayout_79 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_subContainer)
        self.verticalLayout_79.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_79.setSpacing(25)
        self.verticalLayout_79.setObjectName("verticalLayout_79")
        self.bc_aside1_saveAlgorithm_top_container = QtWidgets.QWidget(self.bc_aside1_saveAlgorithm_subContainer)
        self.bc_aside1_saveAlgorithm_top_container.setObjectName("bc_aside1_saveAlgorithm_top_container")
        self.verticalLayout_134 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_top_container)
        self.verticalLayout_134.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_134.setSpacing(0)
        self.verticalLayout_134.setObjectName("verticalLayout_134")
        self.lb_as1_sal_title = QtWidgets.QLabel(self.bc_aside1_saveAlgorithm_top_container)
        self.lb_as1_sal_title.setWordWrap(True)
        self.lb_as1_sal_title.setObjectName("lb_as1_sal_title")
        self.verticalLayout_134.addWidget(self.lb_as1_sal_title)
        self.verticalLayout_79.addWidget(self.bc_aside1_saveAlgorithm_top_container)
        self.bc_aside1_saveAlgorithm_mid_container = QtWidgets.QWidget(self.bc_aside1_saveAlgorithm_subContainer)
        self.bc_aside1_saveAlgorithm_mid_container.setObjectName("bc_aside1_saveAlgorithm_mid_container")
        self.verticalLayout_133 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_mid_container)
        self.verticalLayout_133.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_133.setSpacing(0)
        self.verticalLayout_133.setObjectName("verticalLayout_133")
        self.bc_aside1_saveAlgorithm_sArea = QtWidgets.QScrollArea(self.bc_aside1_saveAlgorithm_mid_container)
        self.bc_aside1_saveAlgorithm_sArea.setWidgetResizable(True)
        self.bc_aside1_saveAlgorithm_sArea.setObjectName("bc_aside1_saveAlgorithm_sArea")
        self.bc_aside1_saveAlgorithm_sAreaContainer = QtWidgets.QWidget()
        self.bc_aside1_saveAlgorithm_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 133, 24))
        self.bc_aside1_saveAlgorithm_sAreaContainer.setObjectName("bc_aside1_saveAlgorithm_sAreaContainer")
        self.verticalLayout_135 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_sAreaContainer)
        self.verticalLayout_135.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_135.setSpacing(0)
        self.verticalLayout_135.setObjectName("verticalLayout_135")
        self.bc_aside1_saveAlgorithm_content = QtWidgets.QWidget(self.bc_aside1_saveAlgorithm_sAreaContainer)
        self.bc_aside1_saveAlgorithm_content.setObjectName("bc_aside1_saveAlgorithm_content")
        self.verticalLayout_136 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_content)
        self.verticalLayout_136.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_136.setSpacing(10)
        self.verticalLayout_136.setObjectName("verticalLayout_136")
        self.salgo_cbox_1 = QtWidgets.QCheckBox(self.bc_aside1_saveAlgorithm_content)
        self.salgo_cbox_1.setObjectName("salgo_cbox_1")
        self.verticalLayout_136.addWidget(self.salgo_cbox_1)
        self.verticalLayout_135.addWidget(self.bc_aside1_saveAlgorithm_content, 0, QtCore.Qt.AlignTop)
        self.bc_aside1_saveAlgorithm_sArea.setWidget(self.bc_aside1_saveAlgorithm_sAreaContainer)
        self.verticalLayout_133.addWidget(self.bc_aside1_saveAlgorithm_sArea)
        self.verticalLayout_79.addWidget(self.bc_aside1_saveAlgorithm_mid_container)
        self.bc_aside1_saveAlgorithm_bot_container = QtWidgets.QWidget(self.bc_aside1_saveAlgorithm_subContainer)
        self.bc_aside1_saveAlgorithm_bot_container.setObjectName("bc_aside1_saveAlgorithm_bot_container")
        self.verticalLayout_132 = QtWidgets.QVBoxLayout(self.bc_aside1_saveAlgorithm_bot_container)
        self.verticalLayout_132.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_132.setSpacing(0)
        self.verticalLayout_132.setObjectName("verticalLayout_132")
        self.verticalLayout_79.addWidget(self.bc_aside1_saveAlgorithm_bot_container)
        self.verticalLayout_70.addWidget(self.bc_aside1_saveAlgorithm_subContainer)
        self.verticalLayout_27.addWidget(self.bc_aside1_saveAlgorithm_container)
        self.swget_aside1.addWidget(self.bc_aside1_saveAlgorithm_page)
        self.verticalLayout_17.addWidget(self.swget_aside1)
        self.verticalLayout_15.addWidget(self.body_content_aside1_mid_container)
        self.body_content_aside1_bot_container = QtWidgets.QWidget(self.area_aside1)
        self.body_content_aside1_bot_container.setObjectName("body_content_aside1_bot_container")
        self.horizontalLayout_12 = QtWidgets.QHBoxLayout(self.body_content_aside1_bot_container)
        self.horizontalLayout_12.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_12.setSpacing(10)
        self.horizontalLayout_12.setObjectName("horizontalLayout_12")
        self.btn_as1_apply = QtWidgets.QPushButton(self.body_content_aside1_bot_container)
        self.btn_as1_apply.setIcon(icon21)
        self.btn_as1_apply.setIconSize(QtCore.QSize(24, 24))
        self.btn_as1_apply.setObjectName("btn_as1_apply")
        self.horizontalLayout_12.addWidget(self.btn_as1_apply)
        self.btn_as1_cancel = QtWidgets.QPushButton(self.body_content_aside1_bot_container)
        self.btn_as1_cancel.setIcon(icon19)
        self.btn_as1_cancel.setIconSize(QtCore.QSize(24, 24))
        self.btn_as1_cancel.setObjectName("btn_as1_cancel")
        self.horizontalLayout_12.addWidget(self.btn_as1_cancel)
        self.verticalLayout_15.addWidget(self.body_content_aside1_bot_container)
        self.horizontalLayout_7.addWidget(self.area_aside1)
        self.area_aside2 = QtWidgets.QWidget(self.body_content_subContainer)
        self.area_aside2.setMinimumSize(QtCore.QSize(350, 0))
        self.area_aside2.setMaximumSize(QtCore.QSize(350, 16777215))
        self.area_aside2.setObjectName("area_aside2")
        self.verticalLayout_14 = QtWidgets.QVBoxLayout(self.area_aside2)
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName("verticalLayout_14")
        self.body_content_aside2_top_container = QtWidgets.QWidget(self.area_aside2)
        self.body_content_aside2_top_container.setObjectName("body_content_aside2_top_container")
        self.horizontalLayout_11 = QtWidgets.QHBoxLayout(self.body_content_aside2_top_container)
        self.horizontalLayout_11.setContentsMargins(15, 15, 15, 15)
        self.horizontalLayout_11.setSpacing(10)
        self.horizontalLayout_11.setObjectName("horizontalLayout_11")
        self.body_content_aside2_top_frame = QtWidgets.QFrame(self.body_content_aside2_top_container)
        self.body_content_aside2_top_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_content_aside2_top_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_content_aside2_top_frame.setObjectName("body_content_aside2_top_frame")
        self.horizontalLayout_14 = QtWidgets.QHBoxLayout(self.body_content_aside2_top_frame)
        self.horizontalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_14.setSpacing(6)
        self.horizontalLayout_14.setObjectName("horizontalLayout_14")
        self.lb_as2_icon = QtWidgets.QLabel(self.body_content_aside2_top_frame)
        self.lb_as2_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_as2_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_as2_icon.setText("")
        self.lb_as2_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark info.svg"))
        self.lb_as2_icon.setObjectName("lb_as2_icon")
        self.horizontalLayout_14.addWidget(self.lb_as2_icon, 0, QtCore.Qt.AlignLeft)
        self.lb_as2_title = QtWidgets.QLabel(self.body_content_aside2_top_frame)
        self.lb_as2_title.setObjectName("lb_as2_title")
        self.horizontalLayout_14.addWidget(self.lb_as2_title)
        self.horizontalLayout_11.addWidget(self.body_content_aside2_top_frame, 0, QtCore.Qt.AlignLeft)
        self.btn_as2_close = QtWidgets.QPushButton(self.body_content_aside2_top_container)
        self.btn_as2_close.setText("")
        self.btn_as2_close.setIcon(icon19)
        self.btn_as2_close.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_close.setObjectName("btn_as2_close")
        self.horizontalLayout_11.addWidget(self.btn_as2_close, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_14.addWidget(self.body_content_aside2_top_container)
        self.body_content_aside2_mid_container = QtWidgets.QWidget(self.area_aside2)
        self.body_content_aside2_mid_container.setObjectName("body_content_aside2_mid_container")
        self.verticalLayout_16 = QtWidgets.QVBoxLayout(self.body_content_aside2_mid_container)
        self.verticalLayout_16.setContentsMargins(20, 20, 20, 20)
        self.verticalLayout_16.setSpacing(20)
        self.verticalLayout_16.setObjectName("verticalLayout_16")
        self.swget_aside2 = QtWidgets.QStackedWidget(self.body_content_aside2_mid_container)
        self.swget_aside2.setObjectName("swget_aside2")
        self.bc_aside2_apanel_page = QtWidgets.QWidget()
        self.bc_aside2_apanel_page.setObjectName("bc_aside2_apanel_page")
        self.verticalLayout_28 = QtWidgets.QVBoxLayout(self.bc_aside2_apanel_page)
        self.verticalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_28.setSpacing(0)
        self.verticalLayout_28.setObjectName("verticalLayout_28")
        self.bc_aside2_apanel_container = QtWidgets.QWidget(self.bc_aside2_apanel_page)
        self.bc_aside2_apanel_container.setObjectName("bc_aside2_apanel_container")
        self.verticalLayout_108 = QtWidgets.QVBoxLayout(self.bc_aside2_apanel_container)
        self.verticalLayout_108.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_108.setSpacing(0)
        self.verticalLayout_108.setObjectName("verticalLayout_108")
        self.bc_aside2_apanel_subContainer = QtWidgets.QWidget(self.bc_aside2_apanel_container)
        self.bc_aside2_apanel_subContainer.setObjectName("bc_aside2_apanel_subContainer")
        self.verticalLayout_113 = QtWidgets.QVBoxLayout(self.bc_aside2_apanel_subContainer)
        self.verticalLayout_113.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_113.setSpacing(25)
        self.verticalLayout_113.setObjectName("verticalLayout_113")
        self.bc_aside2_apanel_top_container = QtWidgets.QWidget(self.bc_aside2_apanel_subContainer)
        self.bc_aside2_apanel_top_container.setObjectName("bc_aside2_apanel_top_container")
        self.verticalLayout_114 = QtWidgets.QVBoxLayout(self.bc_aside2_apanel_top_container)
        self.verticalLayout_114.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_114.setSpacing(15)
        self.verticalLayout_114.setObjectName("verticalLayout_114")
        self.btn_as2_ap_appAdmin = QtWidgets.QPushButton(self.bc_aside2_apanel_top_container)
        icon22 = QtGui.QIcon()
        icon22.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark user-check.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as2_ap_appAdmin.setIcon(icon22)
        self.btn_as2_ap_appAdmin.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_ap_appAdmin.setObjectName("btn_as2_ap_appAdmin")
        self.verticalLayout_114.addWidget(self.btn_as2_ap_appAdmin)
        self.btn_as2_ap_createAccount = QtWidgets.QPushButton(self.bc_aside2_apanel_top_container)
        icon23 = QtGui.QIcon()
        icon23.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark user-plus.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as2_ap_createAccount.setIcon(icon23)
        self.btn_as2_ap_createAccount.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_ap_createAccount.setObjectName("btn_as2_ap_createAccount")
        self.verticalLayout_114.addWidget(self.btn_as2_ap_createAccount)
        self.btn_as2_ap_rmFaveGroups = QtWidgets.QPushButton(self.bc_aside2_apanel_top_container)
        self.btn_as2_ap_rmFaveGroups.setIcon(icon10)
        self.btn_as2_ap_rmFaveGroups.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_ap_rmFaveGroups.setObjectName("btn_as2_ap_rmFaveGroups")
        self.verticalLayout_114.addWidget(self.btn_as2_ap_rmFaveGroups)
        self.verticalLayout_113.addWidget(self.bc_aside2_apanel_top_container, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_108.addWidget(self.bc_aside2_apanel_subContainer)
        self.verticalLayout_28.addWidget(self.bc_aside2_apanel_container)
        self.swget_aside2.addWidget(self.bc_aside2_apanel_page)
        self.bc_aside2_profle_page = QtWidgets.QWidget()
        self.bc_aside2_profle_page.setObjectName("bc_aside2_profle_page")
        self.verticalLayout_32 = QtWidgets.QVBoxLayout(self.bc_aside2_profle_page)
        self.verticalLayout_32.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_32.setSpacing(0)
        self.verticalLayout_32.setObjectName("verticalLayout_32")
        self.bc_aside2_profle_container = QtWidgets.QWidget(self.bc_aside2_profle_page)
        self.bc_aside2_profle_container.setObjectName("bc_aside2_profle_container")
        self.verticalLayout_107 = QtWidgets.QVBoxLayout(self.bc_aside2_profle_container)
        self.verticalLayout_107.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_107.setSpacing(0)
        self.verticalLayout_107.setObjectName("verticalLayout_107")
        self.bc_aside2_profle_subContainer = QtWidgets.QWidget(self.bc_aside2_profle_container)
        self.bc_aside2_profle_subContainer.setObjectName("bc_aside2_profle_subContainer")
        self.verticalLayout_112 = QtWidgets.QVBoxLayout(self.bc_aside2_profle_subContainer)
        self.verticalLayout_112.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_112.setSpacing(25)
        self.verticalLayout_112.setObjectName("verticalLayout_112")
        self.bc_aside2_profile_top_container = QtWidgets.QWidget(self.bc_aside2_profle_subContainer)
        self.bc_aside2_profile_top_container.setObjectName("bc_aside2_profile_top_container")
        self.verticalLayout_115 = QtWidgets.QVBoxLayout(self.bc_aside2_profile_top_container)
        self.verticalLayout_115.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_115.setSpacing(0)
        self.verticalLayout_115.setObjectName("verticalLayout_115")
        self.bc_aside2_profile_name_frame = QtWidgets.QFrame(self.bc_aside2_profile_top_container)
        self.bc_aside2_profile_name_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_profile_name_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_profile_name_frame.setObjectName("bc_aside2_profile_name_frame")
        self.horizontalLayout_30 = QtWidgets.QHBoxLayout(self.bc_aside2_profile_name_frame)
        self.horizontalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_30.setSpacing(0)
        self.horizontalLayout_30.setObjectName("horizontalLayout_30")
        self.lb_as2_prf_hello = QtWidgets.QLabel(self.bc_aside2_profile_name_frame)
        self.lb_as2_prf_hello.setObjectName("lb_as2_prf_hello")
        self.horizontalLayout_30.addWidget(self.lb_as2_prf_hello)
        self.lb_as2_prf_name = QtWidgets.QLabel(self.bc_aside2_profile_name_frame)
        self.lb_as2_prf_name.setObjectName("lb_as2_prf_name")
        self.horizontalLayout_30.addWidget(self.lb_as2_prf_name)
        self.bc_aside2_profile_lb_voskl = QtWidgets.QLabel(self.bc_aside2_profile_name_frame)
        self.bc_aside2_profile_lb_voskl.setObjectName("bc_aside2_profile_lb_voskl")
        self.horizontalLayout_30.addWidget(self.bc_aside2_profile_lb_voskl)
        self.verticalLayout_115.addWidget(self.bc_aside2_profile_name_frame, 0, QtCore.Qt.AlignHCenter)
        self.bc_aside2_profile_id_frame = QtWidgets.QFrame(self.bc_aside2_profile_top_container)
        self.bc_aside2_profile_id_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_profile_id_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_profile_id_frame.setObjectName("bc_aside2_profile_id_frame")
        self.horizontalLayout_29 = QtWidgets.QHBoxLayout(self.bc_aside2_profile_id_frame)
        self.horizontalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_29.setSpacing(0)
        self.horizontalLayout_29.setObjectName("horizontalLayout_29")
        self.lb_as2_prf_textId = QtWidgets.QLabel(self.bc_aside2_profile_id_frame)
        self.lb_as2_prf_textId.setObjectName("lb_as2_prf_textId")
        self.horizontalLayout_29.addWidget(self.lb_as2_prf_textId)
        self.lb_as2_prf_ID = QtWidgets.QLabel(self.bc_aside2_profile_id_frame)
        self.lb_as2_prf_ID.setObjectName("lb_as2_prf_ID")
        self.horizontalLayout_29.addWidget(self.lb_as2_prf_ID)
        self.verticalLayout_115.addWidget(self.bc_aside2_profile_id_frame, 0, QtCore.Qt.AlignHCenter)
        self.verticalLayout_112.addWidget(self.bc_aside2_profile_top_container, 0, QtCore.Qt.AlignHCenter)
        self.bc_aside2_profile_mid_container = QtWidgets.QWidget(self.bc_aside2_profle_subContainer)
        self.bc_aside2_profile_mid_container.setObjectName("bc_aside2_profile_mid_container")
        self.verticalLayout_117 = QtWidgets.QVBoxLayout(self.bc_aside2_profile_mid_container)
        self.verticalLayout_117.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_117.setSpacing(0)
        self.verticalLayout_117.setObjectName("verticalLayout_117")
        self.lb_as2_prf_text = QtWidgets.QLabel(self.bc_aside2_profile_mid_container)
        self.lb_as2_prf_text.setAlignment(QtCore.Qt.AlignCenter)
        self.lb_as2_prf_text.setWordWrap(True)
        self.lb_as2_prf_text.setObjectName("lb_as2_prf_text")
        self.verticalLayout_117.addWidget(self.lb_as2_prf_text)
        self.verticalLayout_112.addWidget(self.bc_aside2_profile_mid_container)
        self.bc_aside2_profile_bot_container = QtWidgets.QWidget(self.bc_aside2_profle_subContainer)
        self.bc_aside2_profile_bot_container.setObjectName("bc_aside2_profile_bot_container")
        self.verticalLayout_116 = QtWidgets.QVBoxLayout(self.bc_aside2_profile_bot_container)
        self.verticalLayout_116.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_116.setSpacing(15)
        self.verticalLayout_116.setObjectName("verticalLayout_116")
        self.btn_as2_prf_changePass = QtWidgets.QPushButton(self.bc_aside2_profile_bot_container)
        icon24 = QtGui.QIcon()
        icon24.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark unlock.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as2_prf_changePass.setIcon(icon24)
        self.btn_as2_prf_changePass.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_prf_changePass.setObjectName("btn_as2_prf_changePass")
        self.verticalLayout_116.addWidget(self.btn_as2_prf_changePass)
        self.btn_as2_prf_logOut = QtWidgets.QPushButton(self.bc_aside2_profile_bot_container)
        icon25 = QtGui.QIcon()
        icon25.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark log-out.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as2_prf_logOut.setIcon(icon25)
        self.btn_as2_prf_logOut.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_prf_logOut.setObjectName("btn_as2_prf_logOut")
        self.verticalLayout_116.addWidget(self.btn_as2_prf_logOut)
        self.verticalLayout_112.addWidget(self.bc_aside2_profile_bot_container)
        self.verticalLayout_107.addWidget(self.bc_aside2_profle_subContainer, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_32.addWidget(self.bc_aside2_profle_container)
        self.swget_aside2.addWidget(self.bc_aside2_profle_page)
        self.bc_aside2_reference_page = QtWidgets.QWidget()
        self.bc_aside2_reference_page.setObjectName("bc_aside2_reference_page")
        self.verticalLayout_31 = QtWidgets.QVBoxLayout(self.bc_aside2_reference_page)
        self.verticalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_31.setSpacing(0)
        self.verticalLayout_31.setObjectName("verticalLayout_31")
        self.bc_aside2_reference_container = QtWidgets.QWidget(self.bc_aside2_reference_page)
        self.bc_aside2_reference_container.setObjectName("bc_aside2_reference_container")
        self.verticalLayout_106 = QtWidgets.QVBoxLayout(self.bc_aside2_reference_container)
        self.verticalLayout_106.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_106.setSpacing(0)
        self.verticalLayout_106.setObjectName("verticalLayout_106")
        self.bc_aside2_reference_subContainer = QtWidgets.QWidget(self.bc_aside2_reference_container)
        self.bc_aside2_reference_subContainer.setObjectName("bc_aside2_reference_subContainer")
        self.verticalLayout_111 = QtWidgets.QVBoxLayout(self.bc_aside2_reference_subContainer)
        self.verticalLayout_111.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_111.setSpacing(25)
        self.verticalLayout_111.setObjectName("verticalLayout_111")
        self.bc_aside2_reference_top_container = QtWidgets.QWidget(self.bc_aside2_reference_subContainer)
        self.bc_aside2_reference_top_container.setObjectName("bc_aside2_reference_top_container")
        self.verticalLayout_118 = QtWidgets.QVBoxLayout(self.bc_aside2_reference_top_container)
        self.verticalLayout_118.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_118.setSpacing(15)
        self.verticalLayout_118.setObjectName("verticalLayout_118")
        self.btn_as2_ref_manual = QtWidgets.QPushButton(self.bc_aside2_reference_top_container)
        icon26 = QtGui.QIcon()
        icon26.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark book.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as2_ref_manual.setIcon(icon26)
        self.btn_as2_ref_manual.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_ref_manual.setObjectName("btn_as2_ref_manual")
        self.verticalLayout_118.addWidget(self.btn_as2_ref_manual)
        self.btn_as2_ref_program = QtWidgets.QPushButton(self.bc_aside2_reference_top_container)
        icon27 = QtGui.QIcon()
        icon27.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark help-circle.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as2_ref_program.setIcon(icon27)
        self.btn_as2_ref_program.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_ref_program.setObjectName("btn_as2_ref_program")
        self.verticalLayout_118.addWidget(self.btn_as2_ref_program)
        self.btn_as2_ref_author = QtWidgets.QPushButton(self.bc_aside2_reference_top_container)
        icon28 = QtGui.QIcon()
        icon28.addPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark github.svg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.btn_as2_ref_author.setIcon(icon28)
        self.btn_as2_ref_author.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_ref_author.setObjectName("btn_as2_ref_author")
        self.verticalLayout_118.addWidget(self.btn_as2_ref_author)
        self.verticalLayout_111.addWidget(self.bc_aside2_reference_top_container, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_106.addWidget(self.bc_aside2_reference_subContainer)
        self.verticalLayout_31.addWidget(self.bc_aside2_reference_container)
        self.swget_aside2.addWidget(self.bc_aside2_reference_page)
        self.bc_aside2_settings_page = QtWidgets.QWidget()
        self.bc_aside2_settings_page.setObjectName("bc_aside2_settings_page")
        self.verticalLayout_30 = QtWidgets.QVBoxLayout(self.bc_aside2_settings_page)
        self.verticalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_30.setSpacing(0)
        self.verticalLayout_30.setObjectName("verticalLayout_30")
        self.bc_aside2_settings_container = QtWidgets.QWidget(self.bc_aside2_settings_page)
        self.bc_aside2_settings_container.setObjectName("bc_aside2_settings_container")
        self.verticalLayout_105 = QtWidgets.QVBoxLayout(self.bc_aside2_settings_container)
        self.verticalLayout_105.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_105.setSpacing(0)
        self.verticalLayout_105.setObjectName("verticalLayout_105")
        self.bc_aside2_settings_subContainer = QtWidgets.QWidget(self.bc_aside2_settings_container)
        self.bc_aside2_settings_subContainer.setObjectName("bc_aside2_settings_subContainer")
        self.verticalLayout_110 = QtWidgets.QVBoxLayout(self.bc_aside2_settings_subContainer)
        self.verticalLayout_110.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_110.setSpacing(25)
        self.verticalLayout_110.setObjectName("verticalLayout_110")
        self.bc_aside2_settings_top_container = QtWidgets.QWidget(self.bc_aside2_settings_subContainer)
        self.bc_aside2_settings_top_container.setObjectName("bc_aside2_settings_top_container")
        self.verticalLayout_119 = QtWidgets.QVBoxLayout(self.bc_aside2_settings_top_container)
        self.verticalLayout_119.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_119.setSpacing(15)
        self.verticalLayout_119.setObjectName("verticalLayout_119")
        self.bc_aside2_settings_language_frame = QtWidgets.QFrame(self.bc_aside2_settings_top_container)
        self.bc_aside2_settings_language_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_settings_language_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_settings_language_frame.setObjectName("bc_aside2_settings_language_frame")
        self.horizontalLayout_34 = QtWidgets.QHBoxLayout(self.bc_aside2_settings_language_frame)
        self.horizontalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_34.setSpacing(0)
        self.horizontalLayout_34.setObjectName("horizontalLayout_34")
        self.bc_aside2_settings_language_title_frame = QtWidgets.QFrame(self.bc_aside2_settings_language_frame)
        self.bc_aside2_settings_language_title_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_settings_language_title_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_settings_language_title_frame.setObjectName("bc_aside2_settings_language_title_frame")
        self.horizontalLayout_32 = QtWidgets.QHBoxLayout(self.bc_aside2_settings_language_title_frame)
        self.horizontalLayout_32.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_32.setSpacing(6)
        self.horizontalLayout_32.setObjectName("horizontalLayout_32")
        self.lb_as2_stg_lang_icon = QtWidgets.QLabel(self.bc_aside2_settings_language_title_frame)
        self.lb_as2_stg_lang_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_as2_stg_lang_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_as2_stg_lang_icon.setText("")
        self.lb_as2_stg_lang_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark globe.svg"))
        self.lb_as2_stg_lang_icon.setScaledContents(True)
        self.lb_as2_stg_lang_icon.setObjectName("lb_as2_stg_lang_icon")
        self.horizontalLayout_32.addWidget(self.lb_as2_stg_lang_icon)
        self.lb_as2_stg_lang_text = QtWidgets.QLabel(self.bc_aside2_settings_language_title_frame)
        self.lb_as2_stg_lang_text.setObjectName("lb_as2_stg_lang_text")
        self.horizontalLayout_32.addWidget(self.lb_as2_stg_lang_text)
        self.horizontalLayout_34.addWidget(self.bc_aside2_settings_language_title_frame, 0, QtCore.Qt.AlignLeft)
        self.bc_aside2_settings_language_btnGroup_frame = QtWidgets.QFrame(self.bc_aside2_settings_language_frame)
        self.bc_aside2_settings_language_btnGroup_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_settings_language_btnGroup_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_settings_language_btnGroup_frame.setObjectName("bc_aside2_settings_language_btnGroup_frame")
        self.horizontalLayout_33 = QtWidgets.QHBoxLayout(self.bc_aside2_settings_language_btnGroup_frame)
        self.horizontalLayout_33.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_33.setSpacing(0)
        self.horizontalLayout_33.setObjectName("horizontalLayout_33")
        self.btn_as2_stg_lang_rus = QtWidgets.QPushButton(self.bc_aside2_settings_language_btnGroup_frame)
        self.btn_as2_stg_lang_rus.setObjectName("btn_as2_stg_lang_rus")
        self.horizontalLayout_33.addWidget(self.btn_as2_stg_lang_rus)
        self.btn_as2_stg_lang_eng = QtWidgets.QPushButton(self.bc_aside2_settings_language_btnGroup_frame)
        self.btn_as2_stg_lang_eng.setObjectName("btn_as2_stg_lang_eng")
        self.horizontalLayout_33.addWidget(self.btn_as2_stg_lang_eng)
        self.horizontalLayout_34.addWidget(self.bc_aside2_settings_language_btnGroup_frame, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_119.addWidget(self.bc_aside2_settings_language_frame)
        self.bc_aside2_settings_ltheme_frame = QtWidgets.QFrame(self.bc_aside2_settings_top_container)
        self.bc_aside2_settings_ltheme_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_settings_ltheme_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_settings_ltheme_frame.setObjectName("bc_aside2_settings_ltheme_frame")
        self.horizontalLayout_35 = QtWidgets.QHBoxLayout(self.bc_aside2_settings_ltheme_frame)
        self.horizontalLayout_35.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_35.setSpacing(0)
        self.horizontalLayout_35.setObjectName("horizontalLayout_35")
        self.bc_aside2_settings_theme_title_frame = QtWidgets.QFrame(self.bc_aside2_settings_ltheme_frame)
        self.bc_aside2_settings_theme_title_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_settings_theme_title_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_settings_theme_title_frame.setObjectName("bc_aside2_settings_theme_title_frame")
        self.horizontalLayout_31 = QtWidgets.QHBoxLayout(self.bc_aside2_settings_theme_title_frame)
        self.horizontalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_31.setSpacing(6)
        self.horizontalLayout_31.setObjectName("horizontalLayout_31")
        self.lb_as2_stg_theme_icon = QtWidgets.QLabel(self.bc_aside2_settings_theme_title_frame)
        self.lb_as2_stg_theme_icon.setMinimumSize(QtCore.QSize(24, 24))
        self.lb_as2_stg_theme_icon.setMaximumSize(QtCore.QSize(24, 24))
        self.lb_as2_stg_theme_icon.setText("")
        self.lb_as2_stg_theme_icon.setPixmap(QtGui.QPixmap(":/dark/icons 24px/dark/dark layout.svg"))
        self.lb_as2_stg_theme_icon.setScaledContents(True)
        self.lb_as2_stg_theme_icon.setObjectName("lb_as2_stg_theme_icon")
        self.horizontalLayout_31.addWidget(self.lb_as2_stg_theme_icon)
        self.lb_as2_stg_theme_text = QtWidgets.QLabel(self.bc_aside2_settings_theme_title_frame)
        self.lb_as2_stg_theme_text.setObjectName("lb_as2_stg_theme_text")
        self.horizontalLayout_31.addWidget(self.lb_as2_stg_theme_text)
        self.horizontalLayout_35.addWidget(self.bc_aside2_settings_theme_title_frame, 0, QtCore.Qt.AlignLeft)
        self.bc_aside2_settings_theme_btnGroup_frame = QtWidgets.QFrame(self.bc_aside2_settings_ltheme_frame)
        self.bc_aside2_settings_theme_btnGroup_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_settings_theme_btnGroup_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_settings_theme_btnGroup_frame.setObjectName("bc_aside2_settings_theme_btnGroup_frame")
        self.verticalLayout_120 = QtWidgets.QVBoxLayout(self.bc_aside2_settings_theme_btnGroup_frame)
        self.verticalLayout_120.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_120.setSpacing(0)
        self.verticalLayout_120.setObjectName("verticalLayout_120")
        self.cbox_as2_stg_theme = QtWidgets.QCheckBox(self.bc_aside2_settings_theme_btnGroup_frame)
        self.cbox_as2_stg_theme.setText("")
        self.cbox_as2_stg_theme.setObjectName("cbox_as2_stg_theme")
        self.verticalLayout_120.addWidget(self.cbox_as2_stg_theme)
        self.horizontalLayout_35.addWidget(self.bc_aside2_settings_theme_btnGroup_frame, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_119.addWidget(self.bc_aside2_settings_ltheme_frame)
        self.verticalLayout_110.addWidget(self.bc_aside2_settings_top_container, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_105.addWidget(self.bc_aside2_settings_subContainer)
        self.verticalLayout_30.addWidget(self.bc_aside2_settings_container)
        self.swget_aside2.addWidget(self.bc_aside2_settings_page)
        self.bc_aside2_viewTestcase_page = QtWidgets.QWidget()
        self.bc_aside2_viewTestcase_page.setObjectName("bc_aside2_viewTestcase_page")
        self.verticalLayout_29 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_page)
        self.verticalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_29.setSpacing(0)
        self.verticalLayout_29.setObjectName("verticalLayout_29")
        self.bc_aside2_viewTestcase_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_page)
        self.bc_aside2_viewTestcase_container.setObjectName("bc_aside2_viewTestcase_container")
        self.verticalLayout_104 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_container)
        self.verticalLayout_104.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_104.setSpacing(0)
        self.verticalLayout_104.setObjectName("verticalLayout_104")
        self.bc_aside2_viewTestcase_subContainer = QtWidgets.QWidget(self.bc_aside2_viewTestcase_container)
        self.bc_aside2_viewTestcase_subContainer.setObjectName("bc_aside2_viewTestcase_subContainer")
        self.verticalLayout_109 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_subContainer)
        self.verticalLayout_109.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_109.setSpacing(25)
        self.verticalLayout_109.setObjectName("verticalLayout_109")
        self.bc_aside2_viewTestcase_top_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_subContainer)
        self.bc_aside2_viewTestcase_top_container.setObjectName("bc_aside2_viewTestcase_top_container")
        self.verticalLayout_121 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_top_container)
        self.verticalLayout_121.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_121.setSpacing(0)
        self.verticalLayout_121.setObjectName("verticalLayout_121")
        self.lb_as2_vtc_title = QtWidgets.QLabel(self.bc_aside2_viewTestcase_top_container)
        self.lb_as2_vtc_title.setWordWrap(True)
        self.lb_as2_vtc_title.setObjectName("lb_as2_vtc_title")
        self.verticalLayout_121.addWidget(self.lb_as2_vtc_title)
        self.verticalLayout_109.addWidget(self.bc_aside2_viewTestcase_top_container)
        self.bc_aside2_viewTestcase_mid_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_subContainer)
        self.bc_aside2_viewTestcase_mid_container.setObjectName("bc_aside2_viewTestcase_mid_container")
        self.verticalLayout_122 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_mid_container)
        self.verticalLayout_122.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_122.setSpacing(0)
        self.verticalLayout_122.setObjectName("verticalLayout_122")
        self.bc_aside2_viewTestcase_sArea = QtWidgets.QScrollArea(self.bc_aside2_viewTestcase_mid_container)
        self.bc_aside2_viewTestcase_sArea.setWidgetResizable(True)
        self.bc_aside2_viewTestcase_sArea.setObjectName("bc_aside2_viewTestcase_sArea")
        self.bc_aside2_viewTestcase_sAreaContainer = QtWidgets.QWidget()
        self.bc_aside2_viewTestcase_sAreaContainer.setGeometry(QtCore.QRect(0, 0, 125, 513))
        self.bc_aside2_viewTestcase_sAreaContainer.setObjectName("bc_aside2_viewTestcase_sAreaContainer")
        self.verticalLayout_123 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_sAreaContainer)
        self.verticalLayout_123.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_123.setSpacing(0)
        self.verticalLayout_123.setObjectName("verticalLayout_123")
        self.bc_aside2_viewTestcase_content = QtWidgets.QWidget(self.bc_aside2_viewTestcase_sAreaContainer)
        self.bc_aside2_viewTestcase_content.setObjectName("bc_aside2_viewTestcase_content")
        self.verticalLayout_124 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_content)
        self.verticalLayout_124.setContentsMargins(0, 0, 10, 0)
        self.verticalLayout_124.setSpacing(10)
        self.verticalLayout_124.setObjectName("verticalLayout_124")
        self.bc_aside2_viewTestcase_1_target_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_content)
        self.bc_aside2_viewTestcase_1_target_container.setObjectName("bc_aside2_viewTestcase_1_target_container")
        self.verticalLayout_129 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_1_target_container)
        self.verticalLayout_129.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_129.setSpacing(5)
        self.verticalLayout_129.setObjectName("verticalLayout_129")
        self.lb_as2_vtc_target_title = QtWidgets.QLabel(self.bc_aside2_viewTestcase_1_target_container)
        self.lb_as2_vtc_target_title.setObjectName("lb_as2_vtc_target_title")
        self.verticalLayout_129.addWidget(self.lb_as2_vtc_target_title)
        self.lb_as2_vtc_target_text = QtWidgets.QLabel(self.bc_aside2_viewTestcase_1_target_container)
        self.lb_as2_vtc_target_text.setWordWrap(True)
        self.lb_as2_vtc_target_text.setObjectName("lb_as2_vtc_target_text")
        self.verticalLayout_129.addWidget(self.lb_as2_vtc_target_text)
        self.verticalLayout_124.addWidget(self.bc_aside2_viewTestcase_1_target_container)
        self.bc_aside2_viewTestcase_2_precondition_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_content)
        self.bc_aside2_viewTestcase_2_precondition_container.setObjectName("bc_aside2_viewTestcase_2_precondition_container")
        self.verticalLayout_128 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_2_precondition_container)
        self.verticalLayout_128.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_128.setSpacing(5)
        self.verticalLayout_128.setObjectName("verticalLayout_128")
        self.lb_as2_vtc_precondition_title = QtWidgets.QLabel(self.bc_aside2_viewTestcase_2_precondition_container)
        self.lb_as2_vtc_precondition_title.setObjectName("lb_as2_vtc_precondition_title")
        self.verticalLayout_128.addWidget(self.lb_as2_vtc_precondition_title)
        self.lb_as2_vtc_precondition_text = QtWidgets.QLabel(self.bc_aside2_viewTestcase_2_precondition_container)
        self.lb_as2_vtc_precondition_text.setWordWrap(True)
        self.lb_as2_vtc_precondition_text.setObjectName("lb_as2_vtc_precondition_text")
        self.verticalLayout_128.addWidget(self.lb_as2_vtc_precondition_text)
        self.verticalLayout_124.addWidget(self.bc_aside2_viewTestcase_2_precondition_container)
        self.bc_aside2_viewTestcase_3_steps_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_content)
        self.bc_aside2_viewTestcase_3_steps_container.setObjectName("bc_aside2_viewTestcase_3_steps_container")
        self.verticalLayout_127 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_3_steps_container)
        self.verticalLayout_127.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_127.setSpacing(5)
        self.verticalLayout_127.setObjectName("verticalLayout_127")
        self.lb_as2_vtc_steps_title = QtWidgets.QLabel(self.bc_aside2_viewTestcase_3_steps_container)
        self.lb_as2_vtc_steps_title.setObjectName("lb_as2_vtc_steps_title")
        self.verticalLayout_127.addWidget(self.lb_as2_vtc_steps_title)
        self.lb_as2_vtc_steps_text = QtWidgets.QLabel(self.bc_aside2_viewTestcase_3_steps_container)
        self.lb_as2_vtc_steps_text.setWordWrap(True)
        self.lb_as2_vtc_steps_text.setObjectName("lb_as2_vtc_steps_text")
        self.verticalLayout_127.addWidget(self.lb_as2_vtc_steps_text)
        self.verticalLayout_124.addWidget(self.bc_aside2_viewTestcase_3_steps_container)
        self.bc_aside2_viewTestcase_4_expectedResult_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_content)
        self.bc_aside2_viewTestcase_4_expectedResult_container.setObjectName("bc_aside2_viewTestcase_4_expectedResult_container")
        self.verticalLayout_126 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_4_expectedResult_container)
        self.verticalLayout_126.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_126.setSpacing(5)
        self.verticalLayout_126.setObjectName("verticalLayout_126")
        self.lb_as2_vtc_expRes_title = QtWidgets.QLabel(self.bc_aside2_viewTestcase_4_expectedResult_container)
        self.lb_as2_vtc_expRes_title.setObjectName("lb_as2_vtc_expRes_title")
        self.verticalLayout_126.addWidget(self.lb_as2_vtc_expRes_title)
        self.lb_as2_vtc_expRes_text = QtWidgets.QLabel(self.bc_aside2_viewTestcase_4_expectedResult_container)
        self.lb_as2_vtc_expRes_text.setWordWrap(True)
        self.lb_as2_vtc_expRes_text.setObjectName("lb_as2_vtc_expRes_text")
        self.verticalLayout_126.addWidget(self.lb_as2_vtc_expRes_text)
        self.verticalLayout_124.addWidget(self.bc_aside2_viewTestcase_4_expectedResult_container)
        self.bc_aside2_viewTestcase_5_actualResult_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_content)
        self.bc_aside2_viewTestcase_5_actualResult_container.setObjectName("bc_aside2_viewTestcase_5_actualResult_container")
        self.verticalLayout_125 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_5_actualResult_container)
        self.verticalLayout_125.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_125.setSpacing(0)
        self.verticalLayout_125.setObjectName("verticalLayout_125")
        self.bc_aside2_viewTestcase_5_actualResult_frame = QtWidgets.QFrame(self.bc_aside2_viewTestcase_5_actualResult_container)
        self.bc_aside2_viewTestcase_5_actualResult_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_viewTestcase_5_actualResult_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_viewTestcase_5_actualResult_frame.setObjectName("bc_aside2_viewTestcase_5_actualResult_frame")
        self.verticalLayout_130 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_5_actualResult_frame)
        self.verticalLayout_130.setContentsMargins(0, 0, 0, 5)
        self.verticalLayout_130.setSpacing(5)
        self.verticalLayout_130.setObjectName("verticalLayout_130")
        self.lb_as2_vtc_actRes_title = QtWidgets.QLabel(self.bc_aside2_viewTestcase_5_actualResult_frame)
        self.lb_as2_vtc_actRes_title.setObjectName("lb_as2_vtc_actRes_title")
        self.verticalLayout_130.addWidget(self.lb_as2_vtc_actRes_title)
        self.lb_as2_vtc_actRes_text = QtWidgets.QLabel(self.bc_aside2_viewTestcase_5_actualResult_frame)
        self.lb_as2_vtc_actRes_text.setWordWrap(True)
        self.lb_as2_vtc_actRes_text.setObjectName("lb_as2_vtc_actRes_text")
        self.verticalLayout_130.addWidget(self.lb_as2_vtc_actRes_text)
        self.verticalLayout_125.addWidget(self.bc_aside2_viewTestcase_5_actualResult_frame)
        self.bc_aside2_viewTestcase_5_actualResult_image_frame = QtWidgets.QFrame(self.bc_aside2_viewTestcase_5_actualResult_container)
        self.bc_aside2_viewTestcase_5_actualResult_image_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.bc_aside2_viewTestcase_5_actualResult_image_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.bc_aside2_viewTestcase_5_actualResult_image_frame.setObjectName("bc_aside2_viewTestcase_5_actualResult_image_frame")
        self.horizontalLayout_36 = QtWidgets.QHBoxLayout(self.bc_aside2_viewTestcase_5_actualResult_image_frame)
        self.horizontalLayout_36.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_36.setSpacing(0)
        self.horizontalLayout_36.setObjectName("horizontalLayout_36")
        self.lb_as2_vtc_actRes_image = QtWidgets.QLabel(self.bc_aside2_viewTestcase_5_actualResult_image_frame)
        self.lb_as2_vtc_actRes_image.setObjectName("lb_as2_vtc_actRes_image")
        self.horizontalLayout_36.addWidget(self.lb_as2_vtc_actRes_image, 0, QtCore.Qt.AlignLeft)
        self.btn_as2_vtc_actRes_image = QtWidgets.QPushButton(self.bc_aside2_viewTestcase_5_actualResult_image_frame)
        self.btn_as2_vtc_actRes_image.setText("")
        self.btn_as2_vtc_actRes_image.setIcon(icon11)
        self.btn_as2_vtc_actRes_image.setIconSize(QtCore.QSize(24, 24))
        self.btn_as2_vtc_actRes_image.setObjectName("btn_as2_vtc_actRes_image")
        self.horizontalLayout_36.addWidget(self.btn_as2_vtc_actRes_image, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_125.addWidget(self.bc_aside2_viewTestcase_5_actualResult_image_frame)
        self.verticalLayout_124.addWidget(self.bc_aside2_viewTestcase_5_actualResult_container)
        self.bc_aside2_viewTestcase_6_status_container = QtWidgets.QWidget(self.bc_aside2_viewTestcase_content)
        self.bc_aside2_viewTestcase_6_status_container.setObjectName("bc_aside2_viewTestcase_6_status_container")
        self.verticalLayout_131 = QtWidgets.QVBoxLayout(self.bc_aside2_viewTestcase_6_status_container)
        self.verticalLayout_131.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_131.setSpacing(5)
        self.verticalLayout_131.setObjectName("verticalLayout_131")
        self.lb_as2_vtc_status_title = QtWidgets.QLabel(self.bc_aside2_viewTestcase_6_status_container)
        self.lb_as2_vtc_status_title.setObjectName("lb_as2_vtc_status_title")
        self.verticalLayout_131.addWidget(self.lb_as2_vtc_status_title)
        self.lb_as2_vtc_status_text = QtWidgets.QLabel(self.bc_aside2_viewTestcase_6_status_container)
        self.lb_as2_vtc_status_text.setWordWrap(True)
        self.lb_as2_vtc_status_text.setObjectName("lb_as2_vtc_status_text")
        self.verticalLayout_131.addWidget(self.lb_as2_vtc_status_text)
        self.verticalLayout_124.addWidget(self.bc_aside2_viewTestcase_6_status_container)
        self.verticalLayout_123.addWidget(self.bc_aside2_viewTestcase_content, 0, QtCore.Qt.AlignTop)
        self.bc_aside2_viewTestcase_sArea.setWidget(self.bc_aside2_viewTestcase_sAreaContainer)
        self.verticalLayout_122.addWidget(self.bc_aside2_viewTestcase_sArea)
        self.verticalLayout_109.addWidget(self.bc_aside2_viewTestcase_mid_container)
        self.verticalLayout_104.addWidget(self.bc_aside2_viewTestcase_subContainer)
        self.verticalLayout_29.addWidget(self.bc_aside2_viewTestcase_container)
        self.swget_aside2.addWidget(self.bc_aside2_viewTestcase_page)
        self.verticalLayout_16.addWidget(self.swget_aside2)
        self.verticalLayout_14.addWidget(self.body_content_aside2_mid_container)
        self.horizontalLayout_7.addWidget(self.area_aside2)
        self.verticalLayout_8.addWidget(self.body_content_subContainer)
        self.verticalLayout_6.addWidget(self.body_content_container)
        self.body_reference_container = QtWidgets.QWidget(self.body_subContainer)
        self.body_reference_container.setObjectName("body_reference_container")
        self.verticalLayout_9 = QtWidgets.QVBoxLayout(self.body_reference_container)
        self.verticalLayout_9.setContentsMargins(10, 5, 15, 5)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.body_reference_subContainer = QtWidgets.QFrame(self.body_reference_container)
        self.body_reference_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_reference_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_reference_subContainer.setObjectName("body_reference_subContainer")
        self.verticalLayout_12 = QtWidgets.QVBoxLayout(self.body_reference_subContainer)
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName("verticalLayout_12")
        self.body_reference_frame = QtWidgets.QFrame(self.body_reference_subContainer)
        self.body_reference_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_reference_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_reference_frame.setObjectName("body_reference_frame")
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout(self.body_reference_frame)
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.lb_ref_manual = QtWidgets.QLabel(self.body_reference_frame)
        self.lb_ref_manual.setObjectName("lb_ref_manual")
        self.horizontalLayout_5.addWidget(self.lb_ref_manual)
        self.btn_ref_manual = QtWidgets.QPushButton(self.body_reference_frame)
        self.btn_ref_manual.setIconSize(QtCore.QSize(24, 24))
        self.btn_ref_manual.setObjectName("btn_ref_manual")
        self.horizontalLayout_5.addWidget(self.btn_ref_manual)
        self.verticalLayout_12.addWidget(self.body_reference_frame, 0, QtCore.Qt.AlignLeft)
        self.verticalLayout_9.addWidget(self.body_reference_subContainer)
        self.verticalLayout_6.addWidget(self.body_reference_container)
        self.body_footer_container = QtWidgets.QWidget(self.body_subContainer)
        self.body_footer_container.setObjectName("body_footer_container")
        self.verticalLayout_10 = QtWidgets.QVBoxLayout(self.body_footer_container)
        self.verticalLayout_10.setContentsMargins(10, 5, 15, 10)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName("verticalLayout_10")
        self.body_footer_subContainer = QtWidgets.QFrame(self.body_footer_container)
        self.body_footer_subContainer.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_footer_subContainer.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_footer_subContainer.setObjectName("body_footer_subContainer")
        self.verticalLayout_11 = QtWidgets.QVBoxLayout(self.body_footer_subContainer)
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName("verticalLayout_11")
        self.body_footer_frame = QtWidgets.QFrame(self.body_footer_subContainer)
        self.body_footer_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.body_footer_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.body_footer_frame.setObjectName("body_footer_frame")
        self.horizontalLayout_6 = QtWidgets.QHBoxLayout(self.body_footer_frame)
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName("horizontalLayout_6")
        self.body_footer_lb_company = QtWidgets.QLabel(self.body_footer_frame)
        self.body_footer_lb_company.setObjectName("body_footer_lb_company")
        self.horizontalLayout_6.addWidget(self.body_footer_lb_company, 0, QtCore.Qt.AlignLeft)
        self.body_footer_lb_version = QtWidgets.QLabel(self.body_footer_frame)
        self.body_footer_lb_version.setObjectName("body_footer_lb_version")
        self.horizontalLayout_6.addWidget(self.body_footer_lb_version, 0, QtCore.Qt.AlignRight)
        self.verticalLayout_11.addWidget(self.body_footer_frame)
        self.verticalLayout_10.addWidget(self.body_footer_subContainer)
        self.verticalLayout_6.addWidget(self.body_footer_container)
        self.verticalLayout.addWidget(self.body_subContainer)
        self.horizontalLayout.addWidget(self.body_container)
        TCMain.setCentralWidget(self.centralwidget)

        self.retranslateUi(TCMain)
        self.swget_main.setCurrentIndex(0)
        self.swget_aside1.setCurrentIndex(0)
        self.swget_aside2.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(TCMain)

    def retranslateUi(self, TCMain):
        _translate = QtCore.QCoreApplication.translate
        TCMain.setWindowTitle(_translate("TCMain", "Automated system «TestСase»"))
        self.btn_mn_home.setText(_translate("TCMain", "Home"))
        self.btn_mn_group.setText(_translate("TCMain", "Test groups"))
        self.btn_mn_fave.setText(_translate("TCMain", "Favourites"))
        self.btn_mn_algo.setText(_translate("TCMain", "Algorithms"))
        self.body_header_lb_slash.setText(_translate("TCMain", "|"))
        self.lb_hdr_title.setText(_translate("TCMain", "Home"))
        self.lb_hm_title.setText(_translate("TCMain", "HOME"))
        self.lb_hm_s1_title.setText(_translate("TCMain", "The purpose of the software product is the automated system «TestCase»"))
        self.lb_hm_s1_text.setText(_translate("TCMain", "The automated Test Case system is a convenient program for creating, storing and editing tests designed to verify the operation of programs and applications. It allows you to group tests, mark important scenarios, save results to a document, and easily manage the entire testing structure.\n"
"\n"
"The program supports account registration and login, and provides different access levels for users and administrators. Built-in functions for customizing the appearance, changing the language, as well as reference materials.\n"
"\n"
"All data is stored on the user\'s computer, without the need for an Internet connection, which ensures security and ease of use.\n"
"\n"
"The automated Test Case system is suitable for both beginners and experienced professionals who need to organize the testing process simply and efficiently."))
        self.lb_hm_s2_title.setText(_translate("TCMain", "Brief information about the definition of a test case"))
        self.lb_hm_s2_text.setText(_translate("TCMain", "A test case is a pre-prepared set of steps, conditions, and expected results designed to test a specific functionality of a software product. It includes a description of the input data, the sequence of actions, and the criteria for successful completion.\n"
"\n"
"Test cases are used in the testing process to identify errors, evaluate system performance, and ensure compliance with requirements. They help to standardize the inspection and simplify the reproduction of defects found."))
        self.lb_gr_title.setText(_translate("TCMain", "TEST GROUPS"))
        self.lb_gr_cp_title.setText(_translate("TCMain", "The control panel"))
        self.lb_gr_select_title.setText(_translate("TCMain", "The selected test group is "))
        self.lb_gr_select_group.setText(_translate("TCMain", "Not selected"))
        self.lb_group_info.setText(_translate("TCMain", "The control panel provides an opportunity to work with test groups: hover over one of the buttons on the control panel to get its description. More detailed information is provided in the corresponding section of the operating manual"))
        self.lb_tc_title.setText(_translate("TCMain", "TEST GROUPS"))
        self.lb_tc_name.setText(_translate("TCMain", "The dogs is veryy happy and playful tooday outside"))
        self.lb_tc_cp_title.setText(_translate("TCMain", "The control panel"))
        self.lb_tc_select_title.setText(_translate("TCMain", "The selected test case is "))
        self.lb_tc_select_group.setText(_translate("TCMain", "Not selected"))
        self.lb_testcase_info.setText(_translate("TCMain", "The control panel provides an opportunity to work with test cases: hover over one of the buttons on the control panel to get its description. More detailed information is provided in the corresponding section of the operating manual"))
        self.lb_al_title.setText(_translate("TCMain", "Estimation of algorithm complexity"))
        self.pte_al_input.setPlaceholderText(_translate("TCMain", "# Enter your code here and click the button below\\n def fib(n):\\n     p2, p1 = 0, 1\\n     for i in range(n):\\n         p2, p1 = p1, p2 + p1\\n     return p2"))
        self.pte_al_output.setPlaceholderText(_translate("TCMain", "The complexity analysis will be displayed here"))
        self.btn_al_analyze.setText(_translate("TCMain", "Analyze"))
        self.btn_al_clear.setText(_translate("TCMain", "Clear"))
        self.btn_al_save.setText(_translate("TCMain", "Save"))
        self.btn_al_history.setText(_translate("TCMain", "Upload from a PY file"))
        self.lb_cm_manual.setText(_translate("TCMain", "You can find the answer to any question in "))
        self.btn_cm_manual.setText(_translate("TCMain", "the user manual"))
        self.lb_as1_title.setText(_translate("TCMain", "Aside1"))
        self.lb_as1_gr_title.setText(_translate("TCMain", "Enter the name of the test group"))
        self.lb_as1_gr_name.setPlaceholderText(_translate("TCMain", "Enter the name of the test group"))
        self.lb_as1_gr_text.setText(_translate("TCMain", "Note:\n"
"The name of the test group may contain the following elements:\n"
"\n"
"> Latin and Cyrillic letters\n"
"> Numbers range from 0 to 9\n"
"> Length from 25 to 50 characters"))
        self.lb_as1_tc_title.setText(_translate("TCMain", "Fill in all the fields below with the data to create or edit a test case"))
        self.lb_as1_tc_target.setText(_translate("TCMain", "Target"))
        self.pte_as1_tc_target.setPlaceholderText(_translate("TCMain", "Enter the target for the test case"))
        self.lb_as1_tc_prescondition.setText(_translate("TCMain", "Precondition"))
        self.pte_as1_tc_precondition.setPlaceholderText(_translate("TCMain", "Enter a precondition for the test case"))
        self.lb_as1_tc_steps.setText(_translate("TCMain", "Steps"))
        self.pte_as1_tc_steps.setPlaceholderText(_translate("TCMain", "Enter the steps for the test case"))
        self.lb_as1_tc_expRes.setText(_translate("TCMain", "Expected result"))
        self.pte_as1_tc_expRes.setPlaceholderText(_translate("TCMain", "Enter the expected result for the test case"))
        self.lb_as1_tc_actRes.setText(_translate("TCMain", "Actual result"))
        self.pte_as1_tc_actRes.setPlaceholderText(_translate("TCMain", "Enter the actual result for the test case"))
        self.lb_as1_tc_actRes_title.setText(_translate("TCMain", "Not selected"))
        self.lb_as1_tc_status.setText(_translate("TCMain", "Status"))
        self.cbox_as1_tc_status.setItemText(0, _translate("TCMain", "Successfully"))
        self.cbox_as1_tc_status.setItemText(1, _translate("TCMain", "Unsuccessfully"))
        self.lb_as1_ap_title.setText(_translate("TCMain", "You must enter the account name to appoint it as an administrator"))
        self.le_as1_ap_name.setPlaceholderText(_translate("TCMain", "Enter the account name"))
        self.lb_as1_ap_text.setText(_translate("TCMain", "To assign this account as an administrator, click on the «Apply« button. And in order to cancel this operation, click the «Cancel» button"))
        self.lb_as1_prf_title.setText(_translate("TCMain", "To register a new account, you must enter the following information:"))
        self.lb_as1_prf_name.setText(_translate("TCMain", "Enter the account name"))
        self.le_as1_prf_name.setPlaceholderText(_translate("TCMain", "Enter the account name"))
        self.lb_as1_prf_pass.setText(_translate("TCMain", "Enter the account password"))
        self.le_as1_prf_pass.setPlaceholderText(_translate("TCMain", "Enter the account password"))
        self.lb_as1_prf_text.setText(_translate("TCMain", "Note:\n"
"The name of the login and password may contain the following elements:\n"
"\n"
"> Latin letters\n"
"> Numbers range from 0 to 9\n"
"> Length from 5 to 25 characters\n"
"\n"
"The password may also contain the following elements:\n"
"\n"
"> Special characters (!, ?, @, #, $, %, +, -, _)"))
        self.lb_as1_sal_title.setText(_translate("TCMain", "Select one or more accounts in order to save their algorithm complexity assessment history"))
        self.salgo_cbox_1.setText(_translate("TCMain", "num — name"))
        self.btn_as1_apply.setText(_translate("TCMain", "Apply"))
        self.btn_as1_cancel.setText(_translate("TCMain", "Cancel"))
        self.lb_as2_title.setText(_translate("TCMain", "Aside2"))
        self.btn_as2_ap_appAdmin.setText(_translate("TCMain", "Appoint a new administrator"))
        self.btn_as2_ap_createAccount.setText(_translate("TCMain", "Creating a new account"))
        self.btn_as2_ap_rmFaveGroups.setText(_translate("TCMain", "Remove all favourites groups"))
        self.lb_as2_prf_hello.setText(_translate("TCMain", "Hello, "))
        self.lb_as2_prf_name.setText(_translate("TCMain", "YOUR NAME"))
        self.bc_aside2_profile_lb_voskl.setText(_translate("TCMain", "!"))
        self.lb_as2_prf_textId.setText(_translate("TCMain", "Your account ID: "))
        self.lb_as2_prf_ID.setText(_translate("TCMain", "YOUR_ID"))
        self.lb_as2_prf_text.setText(_translate("TCMain", "To change your password, click the «Change Password» button if necessary. And to log out of your account, click the «Log out» button"))
        self.btn_as2_prf_changePass.setText(_translate("TCMain", "Change the password"))
        self.btn_as2_prf_logOut.setText(_translate("TCMain", "Log out"))
        self.btn_as2_ref_manual.setText(_translate("TCMain", "User manual"))
        self.btn_as2_ref_program.setText(_translate("TCMain", "About the program"))
        self.btn_as2_ref_author.setText(_translate("TCMain", "About the author"))
        self.lb_as2_stg_lang_text.setText(_translate("TCMain", "Language"))
        self.btn_as2_stg_lang_rus.setText(_translate("TCMain", "Russian "))
        self.btn_as2_stg_lang_eng.setText(_translate("TCMain", "English"))
        self.lb_as2_stg_theme_text.setText(_translate("TCMain", "Theme"))
        self.lb_as2_vtc_title.setText(_translate("TCMain", "All the fields with the test case data are shown below"))
        self.lb_as2_vtc_target_title.setText(_translate("TCMain", "Target"))
        self.lb_as2_vtc_target_text.setText(_translate("TCMain", "Target"))
        self.lb_as2_vtc_precondition_title.setText(_translate("TCMain", "Precondition"))
        self.lb_as2_vtc_precondition_text.setText(_translate("TCMain", "Precondition"))
        self.lb_as2_vtc_steps_title.setText(_translate("TCMain", "Steps"))
        self.lb_as2_vtc_steps_text.setText(_translate("TCMain", "Steps"))
        self.lb_as2_vtc_expRes_title.setText(_translate("TCMain", "Expected result"))
        self.lb_as2_vtc_expRes_text.setText(_translate("TCMain", "Expected result"))
        self.lb_as2_vtc_actRes_title.setText(_translate("TCMain", "Actual result"))
        self.lb_as2_vtc_actRes_text.setText(_translate("TCMain", "Actual result"))
        self.lb_as2_vtc_actRes_image.setText(_translate("TCMain", "Image name"))
        self.lb_as2_vtc_status_title.setText(_translate("TCMain", "Status"))
        self.lb_as2_vtc_status_text.setText(_translate("TCMain", "Status"))
        self.lb_ref_manual.setText(_translate("TCMain", "You can find the answer to any question in "))
        self.btn_ref_manual.setText(_translate("TCMain", "the user manual"))
        self.body_footer_lb_company.setText(_translate("TCMain", "©️ Dmitriev Corporation, 2025"))
        self.body_footer_lb_version.setText(_translate("TCMain", "v3.0.0"))
import resources.tc_resources


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    TCMain = QtWidgets.QMainWindow()
    ui = Ui_TCMain()
    ui.setupUi(TCMain)
    TCMain.show()
    sys.exit(app.exec_())
