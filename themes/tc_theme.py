class change_theme:
    
    light = """
/* Default style */
* {
    border: none;
    background-color: transparent;
    background: none;
    padding: 0;
    margin: 0;
    color: #1b1e22;
    font: 9pt "Segoe UI";
}
#lb_as2_prf_name, #lb_as2_prf_ID {
	font: 63 9pt "Segoe UI Semibold";
}

#lb_gr_select_group,
#lb_tc_select_group {
	color: #55aaff;
    font: 63 9pt "Segoe UI Semibold";
}

/* Background colors */
#centralwidget {
    background-color: #f5f5f5;
}
#area_menu {
    background-color: #eaeaea;
}
#body_header_container, 
#body_footer_container,
#area_aside1, 
#swget_aside1 {
    background-color: #ebebeb;
}
#body_reference_container,
#area_aside2, 
#swget_aside2 {
    background-color: #f0f0f0;
}



/* Main Menu & Header & Reference */
/* > Buttons — Main */
#menu_btnGroup_top_container  QPushButton,
#menu_btnGroup_mid_container  QPushButton {
    text-align: left;
    padding: 12px 30px;
    border-top-left-radius: 10px;
    border-bottom-left-radius: 10px;
}
#menu_btnGroup_top_container  QPushButton::hover,
#menu_btnGroup_mid_container  QPushButton::hover {
    background-color: #ffffff;
    border-right: 6px solid #55aaff;
}

/* > Buttons — Header */
#body_header_container QPushButton {
    padding: 7px 7px;
    border-radius: 10px;
}
#body_header_container QPushButton::hover {
    background-color: #ffffff;
}
#area_menu QPushButton::pressed, 
#body_header_container QPushButton::pressed {
    background-color: #55aaff;
}
#btn_ref_manual, 
#btn_cm_manual {
    font: 63 9pt "Segoe UI Semibold";
    color: #55aaff;
}
#btn_ref_manual::hover, 
#btn_cm_manual::hover {
    color: #4696ff;
}
#btn_ref_manual::pressed, 
#btn_cm_manual::pressed {
    color: #3282ff;
}



/* Aside1 */
/* Aside1 - All Styles & Buttons */
#body_content_aside1_top_container, 
#body_content_aside1_bot_container {
	border-top: 2px solid #f0f0f0;
	border-bottom: 2px solid #f0f0f0;
}
#body_content_aside1_bot_container QPushButton {
	background-color: #eaeaea;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#btn_as1_apply::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #ffffff;
    border-bottom: 6px solid #88da65;
}
#btn_as1_cancel::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #ffffff;
    border-bottom: 6px solid #f55144;
}
#btn_as1_apply::pressed {
    background-color: #88da65;
}
#btn_as1_cancel::pressed {
    background-color: #f55144;
}

/* > Page — Create & Edit Groups || Create & Edit Testcases */
#lb_as1_gr_name,
#bc_aside1_testcase_content QPlainTextEdit {
    background-color: #ffffff;
    border-radius: 15px;
	border: 2px solid #dddddd; 
 	padding: 12px 20px;
}
#lb_as1_gr_name::hover,
#bc_aside1_testcase_content QPlainTextEdit::hover {
	border: 2px solid #55aaff;
	color: #55aaff;
}
#lb_as1_gr_name::pressed,
#bc_aside1_testcase_content QPlainTextEdit::pressed {
	border: 2px solid #55aaff; 
}

/* > Page - Admin: Account, New Admin */
#bc_aside1_apanel_container QLineEdit,
#bc_aside1_profile_mid_container QLineEdit {
    background-color: #ffffff;
    border-radius: 15px;
	border: 2px solid #dddddd; 
 	padding: 12px 20px;
}
#bc_aside1_apanel_container QLineEdit::hover,
#bc_aside1_profile_mid_container QLineEdit::hover {
	border: 2px solid #55aaff;
	color: #55aaff;
}
#bc_aside1_apanel_container QLineEdit::pressed,
#bc_aside1_profile_mid_container QLineEdit::pressed {
	border: 2px solid #55aaff; 
}



/* Aside2 */
/* Aside2 - All Styles & Buttons */
#body_content_aside2_top_container {
    border-top: 2px solid #eaeaea;
	border-bottom: 2px solid #eaeaea;
}

/* > Page — Admin panel */
#bc_aside2_apanel_top_container QPushButton {
	background-color: #eaeaea;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_aside2_apanel_top_container QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #ffffff;
    border-bottom: 6px solid #55aaff;
}
#bc_aside2_apanel_top_container QPushButton::pressed {
    background-color: #55aaff;
}

/* > Page — Profile */
#bc_aside2_profile_bot_container QPushButton {
	background-color: #eaeaea;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_aside2_profile_bot_container QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #ffffff;
    border-bottom: 6px solid #55aaff;
}
#bc_aside2_profile_bot_container QPushButton::pressed {
    background-color: #55aaff;
}

/* > Page — Reference */
#bc_aside2_reference_top_container QPushButton {
	background-color: #eaeaea;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_aside2_reference_top_container QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #ffffff;
    border-bottom: 6px solid #55aaff;
}
#bc_aside2_reference_top_container QPushButton::pressed {
    background-color: #55aaff;
}

/* > Page — Settings */
#bc_aside2_settings_top_container QPushButton {
    text-align: left;
    padding: 7px 7px;
    border-radius: 10px;
}
#bc_aside2_settings_top_container QPushButton::hover {
  	font: 63 9pt "Segoe UI Semibold";
    color: #55aaff;
}
#bc_aside2_settings_top_container QPushButton::pressed {
  	font: 63 9pt "Segoe UI Semibold";
    color: #ffffff;
    background-color: #55aaff;
}

/* > Page — View Testcases */
#lb_as2_vtc_target_text, 
#lb_as2_vtc_precondition_text, 
#lb_as2_vtc_steps_text,
#lb_as2_vtc_expRes_text, 
#lb_as2_vtc_actRes_text, 
#lb_as2_vtc_status_text {
    background-color: #ffffff;
    border-radius: 15px;
	border: 2px solid #dddddd; 
 	padding: 10px 10px;
}
#lb_as2_vtc_target_text::hover, 
#lb_as2_vtc_precondition_text::hover, 
#lb_as2_vtc_steps_text::hover,
#lb_as2_vtc_expRes_text::hover, 
#lb_as2_vtc_actRes_text::hover, 
#lb_as2_vtc_status_text::hover {
	border: 2px solid #55aaff;
	color: #55aaff;
}
#lb_as2_vtc_target_text::pressed, 
#lb_as2_vtc_precondition_text::pressed, 
#lb_as2_vtc_steps_text::pressed,
#lb_as2_vtc_expRes_text::pressed, 
#lb_as2_vtc_actRes_text::pressed, 
#lb_as2_vtc_status_text::pressed {
	border: 2px solid #55aaff; 
}



/* Pages */
/* Pages - All Border */
#body_content_main_subContainer {
    border: 1px solid #eaeaea;
}
/* Pages - Control Panel */
#bc_main_groups_main_cpanel,
#bc_main_testcase_main_cpanel {
    background-color: #ebebeb;
    border-radius: 10px;
}
#bc_main_groups_main_cpanel QPushButton,
#bc_main_testcase_main_cpanel QPushButton {
    padding: 7px 7px;
    border-radius: 10px;
}
#bc_main_groups_main_cpanel QPushButton::hover,
#bc_main_testcase_main_cpanel QPushButton::hover {
    background-color: #ffffff;
}
#bc_main_groups_main_cpanel QPushButton::pressed,
#bc_main_testcase_main_cpanel QPushButton::pressed {
    background-color: #55aaff;
}

/* Page — Home */
#lb_hm_title {
    font: 63 48pt "Segoe UI Semibold";
}
#bc_main_home_section1_title, 
#bc_main_home_section2_title {
    background-color: #eaeaea;
    border-radius: 15px;
}

/* Page — Group */
#lb_gr_title {
    font: 63 36pt "Segoe UI Semibold";
}

/* Page — Testcase */
#lb_tc_title {
    font: 63 24pt "Segoe UI Semibold";
}
#lb_tc_name {
    font: 63 16pt "Segoe UI Semibold";
}

/* Page — Algorithm */
#lb_al_title {
    font: 63 24pt "Segoe UI Semibold";
}
#bc_main_algorithm_bot_subContainer QPushButton {
	background-color: #eaeaea;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_main_algorithm_bot_subContainer QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #ffffff;
    border-bottom: 6px solid #55aaff;
}
#bc_main_algorithm_bot_subContainer QPushButton::pressed {
    background-color: #55aaff;
}
#bc_main_algorithm_mid_subContainer QPlainTextEdit {
    background-color: #ffffff;
    border-radius: 15px;
	border: 2px solid #dddddd; 
 	padding: 10px 10px;
}
#bc_main_algorithm_mid_subContainer QPlainTextEdit::hover,
#bc_main_algorithm_mid_subContainer QPlainTextEdit::pressed {
	border: 2px solid #55aaff;
}



/* Others - ScrollArea, ComboBoox */
/* > ScrollArea - Main & Aside1 & Aside2 */
QScrollArea {
    background-color: transparent;
}
QScrollBar:vertical {
    border: none;
    background: #ebebeb;
    width: 10px;
    margin: 21px 0 21px 0;
    border-radius: 0px;
}
QScrollBar::handle:vertical {
    background: #bbddff;
    min-height: 25px;
    border-radius: 5px;
}
QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    border: none;
    background: #eaeaea;
    height: 20px;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
    subcontrol-origin: margin;
}
QScrollBar::add-line:vertical {
    subcontrol-position: bottom;
}
QScrollBar::sub-line:vertical {
    subcontrol-position: top;
}
QScrollBar::up-arrow:vertical, 
QScrollBar::down-arrow:vertical,
QScrollBar::add-page:vertical, 
QScrollBar::sub-page:vertical {
    background: none;
}
#tc_mid QScrollBar:vertical {
    border: none;
    background: #f0f0f0;
    width: 10px;
    margin: 21px 0 21px 0;
    border-radius: 0px;
}
#tc_mid QScrollBar::add-line:vertical,
#tc_mid QScrollBar::sub-line:vertical {
    border: none;
    background: #f0f0f0;
    height: 20px;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
    subcontrol-origin: margin;
}

/* > ComboBox */
QComboBox {
	padding: 5px 15px;
	border: 1.6px solid #dddddd;
	border-radius: 10px;
	background-color: transparent;
}
QComboBox:hover {
	border: 1.6px solid #55aaff;
}
QComboBox::drop-down {
	subcontrol-origin: padding;
	subcontrol-position: top right;
	width: 35px;
	border-left-width: 3px;
	border-left-color: #dddddd;
	border-left-style: solid;
	border-top-right-radius: 3px;
	border-bottom-right-radius: 3px;
	background-image: url(:/dark/icons 24px/dark/dark chevron-down.svg);
	background-position: center;
	background-repeat: no-reperat;	
}
QComboBox QAbstractItemView {
	padding: 5px 10px;
	border-radius: 5px;
	background-color: #f0f0f0;
	selection-background-color: #55aaff;
}

/* > QCheckBox - Accounts */
#bc_aside1_saveAlgorithm_content QCheckBox {
	spacing: 10px;
}

/* Buttons - Change Icons for Hover & Pressed */

/* > QCheckBox - Accounts*/
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:unchecked {
	image: url(:/dark/icons 24px/dark/dark square.svg);
}
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:checked {
	image: url(:/dark/icons 24px/dark/dark check-square.svg);
}
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:unchecked:hover {
	image: url(:/blue/icons 24px/blue/blue square.svg);
}
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:checked:hover {
	image: url(:/blue/icons 24px/blue/blue check-square.svg);
}

/* > QCheckBox - Theme */
#cbox_as2_stg_theme::indicator:unchecked {
	image: url(:/dark/icons 24px/dark/dark sun.svg);
}
#cbox_as2_stg_theme::indicator:checked {
	image: url(:/dark/icons 24px/dark/dark moon.svg);
}
#cbox_as2_stg_theme::indicator:unchecked::hover {
	image: url(:/others/icons 24px/others/sun.svg);
}
#cbox_as2_stg_theme::indicator:checked::hover {
	image: url(:/others/icons 24px/others/moon.svg);
}


/* > Icons for all buttons */
#btn_mn_menu {
    icon: url(:/dark/icons 24px/dark/dark menu.svg);
}
#btn_mn_home {
    icon: url(:/dark/icons 24px/dark/dark home.svg);
}
#btn_mn_group {
    icon: url(:/dark/icons 24px/dark/dark folder.svg);
}
#btn_mn_fave {
    icon: url(:/dark/icons 24px/dark/dark bookmark.svg);
}
#btn_mn_algo {
    icon: url(:/dark/icons 24px/dark/dark code.svg);
}

#btn_hdr_apanel {
    icon: url(:/dark/icons 24px/dark/dark trello.svg);
}
#btn_hdr_profile {
    icon: url(:/dark/icons 24px/dark/dark user.svg);
}
#btn_hdr_ref {
    icon: url(:/dark/icons 24px/dark/dark info.svg);
}
#btn_hdr_settigns {
    icon: url(:/dark/icons 24px/dark/dark settings.svg);
}

#btn_gr_cp_fave {
    icon: url(:/dark/icons 24px/dark/dark star.svg);
}
#btn_gr_cp_open,
#btn_tc_cp_open,
#btn_as2_vtc_actRes_image {
    icon: url(:/dark/icons 24px/dark/dark external-link.svg);
}
#btn_gr_cp_save {
    icon: url(:/dark/icons 24px/dark/dark save.svg);
}
#btn_gr_cp_add,
#btn_tc_cp_add {
    icon: url(:/dark/icons 24px/dark/dark plus.svg);
}
#btn_gr_cp_edit,
#btn_tc_cp_edit {
    icon: url(:/dark/icons 24px/dark/dark edit.svg);
}
#btn_gr_cp_delete,
#btn_tc_cp_delete {
    icon: url(:/dark/icons 24px/dark/dark trash-2.svg);
}

#btn_al_analyze {
    icon: url(:/dark/icons 24px/dark/dark play.svg);
}
#btn_al_clear {
    icon: url(:/dark/icons 24px/dark/dark delete.svg);
}
#btn_al_save {
    icon: url(:/dark/icons 24px/dark/dark save.svg);
}
#btn_al_history {
    icon: url(:/dark/icons 24px/dark/dark upload.svg);
}

#btn_as1_apply {
    icon: url(:/dark/icons 24px/dark/dark check.svg);
}
#btn_as1_cancel,
#btn_as1_close,
#btn_as2_close,
#btn_as1_tc_actRes_close {
    icon: url(:/dark/icons 24px/dark/dark x.svg);
}
#btn_as1_tc_actRes_image {
    icon: url(:/dark/icons 24px/dark/dark image.svg);
}

#btn_as2_prf_changePass {
    icon: url(:/dark/icons 24px/dark/dark unlock.svg);
}
#btn_as2_prf_logOut {
    icon: url(:/dark/icons 24px/dark/dark log-out.svg);
}

#btn_as2_ref_manual {
    icon: url(:/dark/icons 24px/dark/dark book.svg);
}
#btn_as2_ref_program {
    icon: url(:/dark/icons 24px/dark/dark help-circle.svg);
}
#btn_as2_ref_author {
    icon: url(:/dark/icons 24px/dark/dark github.svg);
}

#btn_as2_ap_appAdmin {
    icon: url(:/dark/icons 24px/dark/dark user-check.svg);
}
#btn_as2_ap_createAccount {
    icon: url(:/dark/icons 24px/dark/dark user-plus.svg);
}
#btn_as2_ap_rmFaveGroups {
    icon: url(:/dark/icons 24px/dark/dark star.svg);
}


/* > QPushButton - Aside1 & Aside2 (X) - Images & (X) */
#btn_as1_close::hover, 
#btn_as2_close::hover,
#btn_as1_tc_actRes_close::hover {
	icon: url(:/blue/icons 24px/blue/blue x.svg);
}
#btn_as1_close::pressed, 
#btn_as2_close::pressed,
#btn_as1_tc_actRes_close::pressed {
	icon: url(:/white/icons 24px/white/white x.svg);
}

/* > QPushButton - Header */
#btn_hdr_apanel::hover {
	icon: url(:/blue/icons 24px/blue/blue trello.svg);
}
#btn_hdr_profile::hover {
	icon: url(:/blue/icons 24px/blue/blue user.svg);
}
#btn_hdr_ref::hover {
	icon: url(:/blue/icons 24px/blue/blue info.svg);
}
#btn_hdr_settigns::hover {
	icon: url(:/blue/icons 24px/blue/blue settings.svg);
}

#btn_hdr_apanel::pressed {
	icon: url(:/white/icons 24px/white/white trello.svg);
}
#btn_hdr_profile::pressed {
	icon: url(:/white/icons 24px/white/white user.svg);
}
#btn_hdr_ref::pressed {
	icon: url(:/white/icons 24px/white/white info.svg);
}
#btn_hdr_settigns::pressed {
	icon: url(:/white/icons 24px/white/white settings.svg);
}

/* > QPushButton - Menu */
#btn_mn_menu::hover {
	icon: url(:/blue/icons 24px/blue/blue menu.svg);
}
#btn_mn_menu::pressed {
	icon: url(:/white/icons 24px/white/white menu.svg);
}

/* > QPushButton - Control Panel for Groups & TestCases - Images & (X) */
#btn_gr_cp_fave::hover {
	icon: url(:/blue/icons 24px/blue/blue star.svg);
}
#btn_gr_cp_open::hover,
#btn_tc_cp_open::hover,
#btn_as2_vtc_actRes_image::hover {
	icon: url(:/blue/icons 24px/blue/blue external-link.svg);
}
#btn_gr_cp_save::hover {
	icon: url(:/blue/icons 24px/blue/blue save.svg);
}
#btn_gr_cp_add::hover,
#btn_tc_cp_add::hover {
	icon: url(:/blue/icons 24px/blue/blue plus.svg);
}
#btn_gr_cp_edit::hover,
#btn_tc_cp_edit::hover {
	icon: url(:/blue/icons 24px/blue/blue edit.svg);
}
#btn_gr_cp_delete::hover,
#btn_tc_cp_delete::hover {
	icon: url(:/blue/icons 24px/blue/blue trash-2.svg);
}

#btn_gr_cp_fave::pressed {
	icon: url(:/white/icons 24px/white/white star.svg);
}
#btn_gr_cp_open::pressed,
#btn_tc_cp_open::pressed,
#btn_as2_vtc_actRes_image::pressed {
	icon: url(:/white/icons 24px/white/white external-link.svg);
}
#btn_gr_cp_save::pressed {
	icon: url(:/white/icons 24px/white/white save.svg);
}
#btn_gr_cp_add::pressed,
#btn_tc_cp_add::pressed {
	icon: url(:/white/icons 24px/white/white plus.svg);
}
#btn_gr_cp_edit::pressed,
#btn_tc_cp_edit::pressed {
	icon: url(:/white/icons 24px/white/white edit.svg);
}
#btn_gr_cp_delete::pressed,
#btn_tc_cp_delete::pressed {
	icon: url(:/white/icons 24px/white/white trash-2.svg);
}

/* > QPushButton - Aside1 & Aside2 - Images & (X) */
#btn_as1_tc_actRes_image::hover {
	icon: url(:/blue/icons 24px/blue/blue image.svg);
}
#btn_as1_tc_actRes_image::pressed {
	icon: url(:/white/icons 24px/white/white image.svg);
}
"""

    dark = """
/* Default style */
* {
    border: none;
    background-color: transparent;
    background: none;
    padding: 0;
    margin: 0;
    color: #d2d2d2;
    font: 9pt "Segoe UI";
}
#lb_as2_prf_name, #lb_as2_prf_ID {
	font: 63 9pt "Segoe UI Semibold";
}

QMessageBox {
    background-color: #2c323c;
}

#lb_gr_select_group,
#lb_tc_select_group {
	color: #55aaff;
    font: 63 9pt "Segoe UI Semibold";
}

/* Background colors */
#centralwidget {
    background-color: #2c323c;
}
#area_menu {
    background-color: #1b1e22;
}
#body_header_container {
    background-color: #1e2226;
}
#body_reference_container {
    background-color: #262c37;
}
#body_footer_container{
    background-color: #21262c;
}
#area_aside1, 
#swget_aside1 {
    background-color: #21262c;
}
#area_aside2, 
#swget_aside2 {
    background-color: #262b32;
}



/* Main Menu & Header & Reference */
/* > Buttons — Main */
#menu_btnGroup_top_container  QPushButton,
#menu_btnGroup_mid_container  QPushButton {
    text-align: left;
    padding: 12px 30px;
    border-top-left-radius: 10px;
    border-bottom-left-radius: 10px;
}
#menu_btnGroup_top_container  QPushButton::hover,
#menu_btnGroup_mid_container  QPushButton::hover {
    background-color: #21252b;
    border-right: 6px solid #55aaff;
}

/* > Buttons — Header */
#body_header_container QPushButton {
    padding: 7px 7px;
    border-radius: 10px;
}
#body_header_container QPushButton::hover {
    background-color: #21252b;
}
#area_menu QPushButton::pressed, 
#body_header_container QPushButton::pressed {
    background-color: #55aaff;
}
#btn_ref_manual, 
#btn_cm_manual {
    font: 63 9pt "Segoe UI Semibold";
    color: #55aaff;
}
#btn_ref_manual::hover, 
#btn_cm_manual::hover {
    color: #4696ff;
}
#btn_ref_manual::pressed, 
#btn_cm_manual::pressed {
    color: #3282ff;
}



/* Aside1 */
/* Aside1 - All Styles & Buttons */
#body_content_aside1_top_container, 
#body_content_aside1_bot_container {
	border-top: 2px solid #262b32;
	border-bottom: 2px solid #262b32;
}
#body_content_aside1_bot_container QPushButton {
	background-color: transparent;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#btn_as1_apply::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #262b32;
    border-bottom: 6px solid #88da65;
}
#btn_as1_cancel::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #262b32;
    border-bottom: 6px solid #f55144;
}
#btn_as1_apply::pressed {
    background-color: #88da65;
}
#btn_as1_cancel::pressed {
    background-color: #f55144;
}

/* > Page — Create & Edit Groups || Create & Edit Testcases */
#lb_as1_gr_name,
#bc_aside1_testcase_content QPlainTextEdit {
    background-color: transparent;
    border-radius: 15px;
	border: 2px solid #272c36; 
 	padding: 12px 20px;
}
#lb_as1_gr_name::hover,
#bc_aside1_testcase_content QPlainTextEdit::hover {
	border: 2px solid #55aaff;
	color: #55aaff;
}
#lb_as1_gr_name::pressed,
#bc_aside1_testcase_content QPlainTextEdit::pressed {
	border: 2px solid #55aaff; 
}

/* > Page - Admin: Account, New Admin */
#bc_aside1_apanel_container QLineEdit,
#bc_aside1_profile_mid_container QLineEdit {
    background-color: transparent;
    border-radius: 15px;
	border: 2px solid #272c36; 
 	padding: 12px 20px;
}
#bc_aside1_apanel_container QLineEdit::hover,
#bc_aside1_profile_mid_container QLineEdit::hover {
	border: 2px solid #55aaff;
	color: #55aaff;
}
#bc_aside1_apanel_container QLineEdit::pressed,
#bc_aside1_profile_mid_container QLineEdit::pressed {
	border: 2px solid #55aaff; 
}



/* Aside2 */
/* Aside2 - All Styles & Buttons */
#body_content_aside2_top_container {
    border-top: 2px solid #21262c;
	border-bottom: 2px solid #21262c;
}

/* > Page — Admin panel */
#bc_aside2_apanel_top_container QPushButton {
	background-color: #21262c;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_aside2_apanel_top_container QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #21262c;
    border-bottom: 6px solid #55aaff;
}
#bc_aside2_apanel_top_container QPushButton::pressed {
    background-color: #55aaff;
}

/* > Page — Profile */
#bc_aside2_profile_bot_container QPushButton {
	background-color: #21262c;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_aside2_profile_bot_container QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #1e2226;
    border-bottom: 6px solid #55aaff;
}
#bc_aside2_profile_bot_container QPushButton::pressed {
    background-color: #55aaff;
}

/* > Page — Reference */
#bc_aside2_reference_top_container QPushButton {
	background-color: #21262c;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_aside2_reference_top_container QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #1e2226;
    border-bottom: 6px solid #55aaff;
}
#bc_aside2_reference_top_container QPushButton::pressed {
    background-color: #55aaff;
}

/* > Page — Settings */
#bc_aside2_settings_top_container QPushButton {
    text-align: left;
    padding: 7px 7px;
    border-radius: 10px;
}
#bc_aside2_settings_top_container QPushButton::hover {
  	font: 63 9pt "Segoe UI Semibold";
    color: #55aaff;
}
#bc_aside2_settings_top_container QPushButton::pressed {
  	font: 63 9pt "Segoe UI Semibold";
    color: #ffffff;
    background-color: #55aaff;
}

/* > Page — View Testcases */
#lb_as2_vtc_target_text, 
#lb_as2_vtc_precondition_text, 
#lb_as2_vtc_steps_text,
#lb_as2_vtc_expRes_text, 
#lb_as2_vtc_actRes_text, 
#lb_as2_vtc_status_text {
    background-color: transparent;
    border-radius: 15px;
	border: 2px solid #21262c; 
 	padding: 10px 10px;
}
#lb_as2_vtc_target_text::hover, 
#lb_as2_vtc_precondition_text::hover, 
#lb_as2_vtc_steps_text::hover,
#lb_as2_vtc_expRes_text::hover, 
#lb_as2_vtc_actRes_text::hover, 
#lb_as2_vtc_status_text::hover {
	border: 2px solid #55aaff;
	color: #55aaff;
}
#lb_as2_vtc_target_text::pressed, 
#lb_as2_vtc_precondition_text::pressed, 
#lb_as2_vtc_steps_text::pressed,
#lb_as2_vtc_expRes_text::pressed, 
#lb_as2_vtc_actRes_text::pressed, 
#lb_as2_vtc_status_text::pressed {
	border: 2px solid #55aaff; 
}



/* Pages */
/* Pages - All Border */
#body_content_main_subContainer {
    border: 1px solid #262b32;
}
/* Pages - Control Panel */
#bc_main_groups_main_cpanel,
#bc_main_testcase_main_cpanel {
    background-color: #1f2126;
    border-radius: 10px;
}
#bc_main_groups_main_cpanel QPushButton,
#bc_main_testcase_main_cpanel QPushButton {
    padding: 7px 7px;
    border-radius: 10px;
}
#bc_main_groups_main_cpanel QPushButton::hover,
#bc_main_testcase_main_cpanel QPushButton::hover {
    background-color: #21252b;
}
#bc_main_groups_main_cpanel QPushButton::pressed,
#bc_main_testcase_main_cpanel QPushButton::pressed {
    background-color: #55aaff;
}

/* Page — Home */
#lb_hm_title {
    font: 63 48pt "Segoe UI Semibold";
}
#bc_main_home_section1_title, 
#bc_main_home_section2_title {
    background-color: #1f2126;
    border-radius: 15px;
}

/* Page — Group */
#lb_gr_title {
    font: 63 36pt "Segoe UI Semibold";
}

/* Page — Testcase */
#lb_tc_title {
    font: 63 24pt "Segoe UI Semibold";
}
#lb_tc_name {
    font: 63 16pt "Segoe UI Semibold";
}

/* Page — Algorithm */
#lb_al_title {
    font: 63 24pt "Segoe UI Semibold";
}
#bc_main_algorithm_bot_subContainer QPushButton {
	background-color: #262b32;
    text-align: left;
    padding: 12px 30px;
    border-radius: 10px;
}
#bc_main_algorithm_bot_subContainer QPushButton::hover {
	border-bottom-left-radius: 0;
	border-bottom-right-radius: 0;
    background-color: #21262c;
    border-bottom: 6px solid #55aaff;
}
#bc_main_algorithm_bot_subContainer QPushButton::pressed {
    background-color: #55aaff;
}
#bc_main_algorithm_mid_subContainer QPlainTextEdit {
    background-color: #21262c;
    border-radius: 15px;
	border: 2px solid #272c36; 
 	padding: 10px 10px;
}
#bc_main_algorithm_mid_subContainer QPlainTextEdit::hover,
#bc_main_algorithm_mid_subContainer QPlainTextEdit::pressed {
	border: 2px solid #55aaff;
}



/* Others - ScrollArea, ComboBoox */
/* > ScrollArea - Main & Aside1 & Aside2 */
QScrollArea {
    background-color: transparent;
}
QScrollBar:vertical {
    border: none;
    background: #272c36;
    width: 10px;
    margin: 21px 0 21px 0;
    border-radius: 0px;
}
QScrollBar::handle:vertical {
    background: #bbddff;
    min-height: 25px;
    border-radius: 5px;
}
QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    border: none;
    background: #21252b;
    height: 20px;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
    subcontrol-origin: margin;
}
QScrollBar::add-line:vertical {
    subcontrol-position: bottom;
}
QScrollBar::sub-line:vertical {
    subcontrol-position: top;
}
QScrollBar::up-arrow:vertical, 
QScrollBar::down-arrow:vertical,
QScrollBar::add-page:vertical, 
QScrollBar::sub-page:vertical {
    background: none;
}
#tc_mid QScrollBar:vertical {
    border: none;
    background: #272c36;
    width: 10px;
    margin: 21px 0 21px 0;
    border-radius: 0px;
}
#tc_mid QScrollBar::add-line:vertical,
#tc_mid QScrollBar::sub-line:vertical {
    border: none;
    background: #21252b;
    height: 20px;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
    subcontrol-origin: margin;
}

/* > ComboBox */
QComboBox {
	padding: 5px 15px;
	border: 1.6px solid #272c36;
	border-radius: 10px;
	background-color: transparent;
}
QComboBox:hover {
	border: 1.6px solid #55aaff;
}
QComboBox::drop-down {
	subcontrol-origin: padding;
	subcontrol-position: top right;
	width: 35px;
	border-left-width: 3px;
	border-left-color: #272c36;
	border-left-style: solid;
	border-top-right-radius: 3px;
	border-bottom-right-radius: 3px;
	background-image: url(:/gray/icons 24px/gray/gray chevron-down.svg);
	background-position: center;
	background-repeat: no-reperat;	
}
QComboBox QAbstractItemView {
	padding: 5px 10px;
	border-radius: 5px;
	background-color: #2c313c;
	selection-background-color: #55aaff;
}
QToolTip {
	background-color: #262c37;
}

/* > QCheckBox - Accounts */
#bc_aside1_saveAlgorithm_content QCheckBox {
	spacing: 10px;
}

/* Buttons - Change Icons for Hover & Pressed */

/* > QCheckBox - Accounts*/
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:unchecked {
	image: url(:/gray/icons 24px/gray/gray square.svg);
}
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:checked {
	image: url(:/gray/icons 24px/gray/gray check-square.svg);
}
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:unchecked:hover {
	image: url(:/blue/icons 24px/blue/blue square.svg);
}
#bc_aside1_saveAlgorithm_content QCheckBox::indicator:checked:hover {
	image: url(:/blue/icons 24px/blue/blue check-square.svg);
}

/* > QCheckBox - Theme */
#cbox_as2_stg_theme::indicator:unchecked {
	image: url(:/gray/icons 24px/gray/gray sun.svg);
}
#cbox_as2_stg_theme::indicator:checked {
	image: url(:/gray/icons 24px/gray/gray moon.svg);
}
#cbox_as2_stg_theme::indicator:unchecked::hover {
	image: url(:/others/icons 24px/others/sun.svg);
}
#cbox_as2_stg_theme::indicator:checked::hover {
	image: url(:/others/icons 24px/others/moon.svg);
}


/* > Icons for all buttons */
#btn_mn_menu {
    icon: url(:/gray/icons 24px/gray/gray menu.svg);
}
#btn_mn_home {
    icon: url(:/gray/icons 24px/gray/gray home.svg);
}
#btn_mn_group {
    icon: url(:/gray/icons 24px/gray/gray folder.svg);
}
#btn_mn_fave {
    icon: url(:/gray/icons 24px/gray/gray bookmark.svg);
}
#btn_mn_algo {
    icon: url(:/gray/icons 24px/gray/gray code.svg);
}

#btn_hdr_apanel {
    icon: url(:/gray/icons 24px/gray/gray trello.svg);
}
#btn_hdr_profile {
    icon: url(:/gray/icons 24px/gray/gray user.svg);
}
#btn_hdr_ref {
    icon: url(:/gray/icons 24px/gray/gray info.svg);
}
#btn_hdr_settigns {
    icon: url(:/gray/icons 24px/gray/gray settings.svg);
}

#btn_gr_cp_fave {
    icon: url(:/gray/icons 24px/gray/gray star.svg);
}
#btn_gr_cp_open,
#btn_tc_cp_open,
#btn_as2_vtc_actRes_image {
    icon: url(:/gray/icons 24px/gray/gray external-link.svg);
}
#btn_gr_cp_save {
    icon: url(:/gray/icons 24px/gray/gray save.svg);
}
#btn_gr_cp_add,
#btn_tc_cp_add {
    icon: url(:/gray/icons 24px/gray/gray plus.svg);
}
#btn_gr_cp_edit,
#btn_tc_cp_edit {
    icon: url(:/gray/icons 24px/gray/gray edit.svg);
}
#btn_gr_cp_delete,
#btn_tc_cp_delete {
    icon: url(:/gray/icons 24px/gray/gray trash-2.svg);
}

#btn_al_analyze {
    icon: url(:/gray/icons 24px/gray/gray play.svg);
}
#btn_al_clear {
    icon: url(:/gray/icons 24px/gray/gray delete.svg);
}
#btn_al_save {
    icon: url(:/gray/icons 24px/gray/gray save.svg);
}
#btn_al_history {
    icon: url(:/gray/icons 24px/gray/gray upload.svg);
}

#btn_as1_apply {
    icon: url(:/gray/icons 24px/gray/gray check.svg);
}
#btn_as1_cancel,
#btn_as1_close,
#btn_as2_close,
#btn_as1_tc_actRes_close {
    icon: url(:/gray/icons 24px/gray/gray x.svg);
}
#btn_as1_tc_actRes_image {
    icon: url(:/gray/icons 24px/gray/gray image.svg);
}

#btn_as2_prf_changePass {
    icon: url(:/gray/icons 24px/gray/gray unlock.svg);
}
#btn_as2_prf_logOut {
    icon: url(:/gray/icons 24px/gray/gray log-out.svg);
}

#btn_as2_ref_manual {
    icon: url(:/gray/icons 24px/gray/gray book.svg);
}
#btn_as2_ref_program {
    icon: url(:/gray/icons 24px/gray/gray help-circle.svg);
}
#btn_as2_ref_author {
    icon: url(:/gray/icons 24px/gray/gray github.svg);
}

#btn_as2_ap_appAdmin {
    icon: url(:/gray/icons 24px/gray/gray user-check.svg);
}
#btn_as2_ap_createAccount {
    icon: url(:/gray/icons 24px/gray/gray user-plus.svg);
}
#btn_as2_ap_rmFaveGroups {
    icon: url(:/gray/icons 24px/gray/gray star.svg);
}


/* > QPushButton - Aside1 & Aside2 (X) - Images & (X) */
#btn_as1_close::hover, 
#btn_as2_close::hover,
#btn_as1_tc_actRes_close::hover {
	icon: url(:/blue/icons 24px/blue/blue x.svg);
}
#btn_as1_close::pressed, 
#btn_as2_close::pressed,
#btn_as1_tc_actRes_close::pressed {
	icon: url(:/white/icons 24px/white/white x.svg);
}

/* > QPushButton - Header */
#btn_hdr_apanel::hover {
	icon: url(:/blue/icons 24px/blue/blue trello.svg);
}
#btn_hdr_profile::hover {
	icon: url(:/blue/icons 24px/blue/blue user.svg);
}
#btn_hdr_ref::hover {
	icon: url(:/blue/icons 24px/blue/blue info.svg);
}
#btn_hdr_settigns::hover {
	icon: url(:/blue/icons 24px/blue/blue settings.svg);
}

#btn_hdr_apanel::pressed {
	icon: url(:/white/icons 24px/white/white trello.svg);
}
#btn_hdr_profile::pressed {
	icon: url(:/white/icons 24px/white/white user.svg);
}
#btn_hdr_ref::pressed {
	icon: url(:/white/icons 24px/white/white info.svg);
}
#btn_hdr_settigns::pressed {
	icon: url(:/white/icons 24px/white/white settings.svg);
}

/* > QPushButton - Menu */
#btn_mn_menu::hover {
	icon: url(:/blue/icons 24px/blue/blue menu.svg);
}
#btn_mn_menu::pressed {
	icon: url(:/white/icons 24px/white/white menu.svg);
}

/* > QPushButton - Control Panel for Groups & TestCases - Images & (X) */
#btn_gr_cp_fave::hover {
	icon: url(:/blue/icons 24px/blue/blue star.svg);
}
#btn_gr_cp_open::hover,
#btn_tc_cp_open::hover,
#btn_as2_vtc_actRes_image::hover {
	icon: url(:/blue/icons 24px/blue/blue external-link.svg);
}
#btn_gr_cp_save::hover {
	icon: url(:/blue/icons 24px/blue/blue save.svg);
}
#btn_gr_cp_add::hover,
#btn_tc_cp_add::hover {
	icon: url(:/blue/icons 24px/blue/blue plus.svg);
}
#btn_gr_cp_edit::hover,
#btn_tc_cp_edit::hover {
	icon: url(:/blue/icons 24px/blue/blue edit.svg);
}
#btn_gr_cp_delete::hover,
#btn_tc_cp_delete::hover {
	icon: url(:/blue/icons 24px/blue/blue trash-2.svg);
}

#btn_gr_cp_fave::pressed {
	icon: url(:/white/icons 24px/white/white star.svg);
}
#btn_gr_cp_open::pressed,
#btn_tc_cp_open::pressed,
#btn_as2_vtc_actRes_image::pressed {
	icon: url(:/white/icons 24px/white/white external-link.svg);
}
#btn_gr_cp_save::pressed {
	icon: url(:/white/icons 24px/white/white save.svg);
}
#btn_gr_cp_add::pressed,
#btn_tc_cp_add::pressed {
	icon: url(:/white/icons 24px/white/white plus.svg);
}
#btn_gr_cp_edit::pressed,
#btn_tc_cp_edit::pressed {
	icon: url(:/white/icons 24px/white/white edit.svg);
}
#btn_gr_cp_delete::pressed,
#btn_tc_cp_delete::pressed {
	icon: url(:/white/icons 24px/white/white trash-2.svg);
}

/* > QPushButton - Aside1 & Aside2 - Images & (X) */
#btn_as1_tc_actRes_image::hover {
	icon: url(:/blue/icons 24px/blue/blue image.svg);
}
#btn_as1_tc_actRes_image::pressed {
	icon: url(:/white/icons 24px/white/white image.svg);
}
"""
