"""Application colors and styles for the production desktop."""

from pathlib import Path

_ICON_DIRECTORY = Path(__file__).resolve().parent / "assets"

APP_STYLE = """
QWidget { color: #eeeaf4; font-family: 'Segoe UI'; font-size: 10pt; }
QMainWindow { background: #111216; }
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QListWidget {
  background: #1b1c22;
  color: #eeeaf4;
  border: 1px solid #41404b;
  border-radius: 6px;
  padding: 6px;
  selection-background-color: #63458a;
  selection-color: #ffffff;
}
QComboBox QAbstractItemView {
  background: #1b1c22;
  color: #eeeaf4;
  selection-background-color: #63458a;
}
QComboBox { padding-right: 32px; }
QComboBox::drop-down {
  subcontrol-origin: border;
  subcontrol-position: top right;
  width: 27px;
  background: #352b40;
  border-left: 1px solid #665174;
  border-top-right-radius: 5px;
  border-bottom-right-radius: 5px;
}
QComboBox::drop-down:hover { background: #493958; }
QComboBox::down-arrow {
  image: url("__MENU_ICON__");
  width: 12px;
  height: 12px;
}
QSpinBox, QDoubleSpinBox { padding-right: 32px; }
QSpinBox::up-button, QDoubleSpinBox::up-button {
  subcontrol-origin: border;
  subcontrol-position: top right;
  width: 27px;
  background: #352b40;
  border-left: 1px solid #665174;
  border-top-right-radius: 5px;
}
QSpinBox::down-button, QDoubleSpinBox::down-button {
  subcontrol-origin: border;
  subcontrol-position: bottom right;
  width: 27px;
  background: #352b40;
  border-left: 1px solid #665174;
  border-top: 1px solid #574665;
  border-bottom-right-radius: 5px;
}
QSpinBox::up-button:hover, QDoubleSpinBox::up-button:hover,
QSpinBox::down-button:hover, QDoubleSpinBox::down-button:hover {
  background: #493958;
}
QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {
  image: url("__UP_ICON__");
  width: 12px;
  height: 12px;
}
QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {
  image: url("__DOWN_ICON__");
  width: 12px;
  height: 12px;
}
QTabWidget::pane { border: 1px solid #41404b; }
QTabBar::tab { background: #24212c; color: #d9d5e0; padding: 10px 16px; }
QTabBar::tab:selected { background: #463456; color: #ffffff; }
QPushButton {
  background: #24252d;
  color: #d9d5e0;
  border: 1px solid #383943;
  border-radius: 9px;
  padding: 9px 13px;
}
QPushButton:hover { background: #302d38; border-color: #5b4a72; }
QPushButton:pressed { background: #3a3345; }
QPushButton:disabled { background: #1b1c21; color: #6e6c75; border-color: #292a30; }
QWidget#sidebar { background: #191720; border-right: 1px solid #302938; }
QWidget#recentSection {
  background: #2a2235;
  border: 1px solid #49395e;
  border-radius: 11px;
}
QLabel#brand { color: #f4f1f8; font-size: 16pt; font-weight: 700; }
QLabel#brandMark { background: transparent; border: 0; }
QLabel#eyebrow { color: #888691; font-size: 8pt; font-weight: 700; }
QToolButton#sidebarMode {
  background: #3a2d48;
  color: #f0e8f8;
  border: 1px solid #765b90;
  border-radius: 8px;
  font-size: 9pt;
  min-width: 40px;
  min-height: 30px;
  padding: 5px 7px;
  text-align: center;
}
QToolButton#sidebarMode:hover { background: #4b3a5e; border-color: #a27dc2; }
QToolButton#sidebarMode:checked { background: #433450; }
QToolButton#sidebarMode:checked:hover { background: #544064; }
QToolButton#allChatsToggle {
  background: transparent;
  color: #bca8d1;
  border: 0;
  border-radius: 7px;
  font-size: 8pt;
  font-weight: 700;
  padding: 8px 7px;
  text-align: left;
}
QToolButton#allChatsToggle:hover { background: #30263d; color: #e5d4f7; }
QScrollArea#allChatsScroll, QWidget#allChatsContent {
  background: transparent;
  border: 0;
}
QScrollArea#allChatsScroll::viewport { background: transparent; border: 0; }
QScrollBar:vertical { background: transparent; width: 7px; margin: 2px 0; }
QScrollBar::handle:vertical {
  background: #465665;
  border-radius: 3px;
  min-height: 24px;
}
QScrollBar::handle:vertical:hover { background: #6d879a; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
  background: transparent;
}
QPushButton#newConversation {
  background: #292430;
  color: #eadffc;
  border: 1px solid #49375f;
  border-radius: 9px;
  padding: 10px 12px;
  text-align: left;
}
QPushButton#newConversation:hover, QPushButton#nav:hover { background: #29252f; }
QPushButton#newConversation[collapsed="true"] {
  text-align: center;
  padding-left: 4px;
  padding-right: 4px;
}
QPushButton#nav {
  background: transparent;
  color: #b5b2bd;
  border: 0;
  border-radius: 8px;
  padding: 10px 12px;
  text-align: left;
}
QPushButton#nav[active="true"] { background: #2b2536; color: #decaff; }
QPushButton#nav[collapsed="true"] {
  text-align: center;
  padding-left: 4px;
  padding-right: 4px;
}
QPushButton#recent {
  background: transparent;
  color: #c4bacf;
  border: 0;
  border-radius: 7px;
  padding: 7px 10px;
  text-align: left;
}
QPushButton#recent:hover { background: #382d46; color: #f0e5fa; }
QPushButton#recent:checked, QPushButton#recent[active="true"] {
  background: #463456;
  color: #f3eaff;
  border-left: 3px solid #b48ae2;
}
QWidget#conversationRow { background: transparent; }
QToolButton#deleteConversation {
  background: transparent;
  color: #aaa2b4;
  border: 0;
  border-radius: 6px;
  font-size: 13pt;
  padding: 0;
}
QToolButton#deleteConversation:hover { background: #51313e; color: #ffdce5; }
QLabel#statusPill {
  background: #202127;
  border: 1px solid #34353e;
  border-radius: 12px;
  color: #c4c1ca;
  padding: 5px 10px;
}
QLabel#storageNotice {
  background: #201c29;
  border: 1px solid #3f3352;
  border-radius: 8px;
  color: #c8b2ed;
  padding: 8px 10px;
  font-size: 8pt;
}
QLineEdit#prompt {
  background: #191a20;
  border: 1px solid #41414c;
  border-radius: 11px;
  color: #f1edf7;
  padding: 11px 13px;
  min-height: 24px;
  selection-background-color: #7150a8;
}
QLineEdit#prompt:focus { background: #1d1a24; border: 1px solid #a77de2; }
QLineEdit#prompt:disabled { color: #898691; border-color: #303139; }
QWidget#messageHost { background: #111216; }
QFrame#assistantResponse {
  background: #211c29;
  border: 1px solid #51415f;
  border-radius: 12px;
}
QLabel#assistantRole { color: #b99bdc; font-size: 8pt; font-weight: 700; }
QLabel#assistantContent { color: #e8e2ef; }
QTextBrowser#assistantContent { color: #e8e2ef; background: transparent; border: 0; }
QLabel#thinkingIndicator { color: #b99bdc; font-style: italic; padding-top: 3px; }
QFrame#userMessage { background: transparent; border: 0; }
QLabel#userRole { color: #a5a1ad; font-size: 8pt; font-weight: 700; }
QLabel#userContent { color: #dedbe5; }
QTextBrowser#userContent { color: #dedbe5; background: transparent; border: 0; }
QFrame#errorMessage {
  background: #2b2026;
  border: 1px solid #63404b;
  border-radius: 12px;
}
QFrame#systemMessage { background: #191a20; border: 1px solid #3a3942; border-radius: 8px; }
QTextBrowser#systemContent { color: #aaa5b3; background: transparent; border: 0; }
QLabel#errorRole { color: #edabbc; font-size: 8pt; font-weight: 700; }
QLabel#errorContent { color: #f0dbe0; }
QTextBrowser#errorContent { color: #f0dbe0; background: transparent; border: 0; }
QLabel#messageTimestamp { color: #85818d; font-size: 8pt; }
QPushButton#send {
  background: #9565e0;
  color: white;
  border: 0;
  border-radius: 8px;
  padding: 8px 14px;
  font-weight: 650;
}
QPushButton#send:hover { background: #a779ef; }
QPushButton#send:disabled { background: #45404f; color: #aaa4b5; }
QScrollArea { background: transparent; border: 0; }
"""
APP_STYLE = (
    APP_STYLE.replace("__MENU_ICON__", (_ICON_DIRECTORY / "menu.png").as_posix())
    .replace("__UP_ICON__", (_ICON_DIRECTORY / "up.png").as_posix())
    .replace("__DOWN_ICON__", (_ICON_DIRECTORY / "down.png").as_posix())
)
