import sys
import random
import string
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_PasswordGenerator(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(400, 520)
        MainWindow.setMinimumSize(QtCore.QSize(400, 520))
        MainWindow.setMaximumSize(QtCore.QSize(400, 520))

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setStyleSheet("background-color: #1e1e2f; color: #ffffff; font-family: 'Segoe UI', Arial;")
        self.centralwidget.setObjectName("centralwidget")

        self.label_title = QtWidgets.QLabel(self.centralwidget)
        self.label_title.setGeometry(QtCore.QRect(20, 20, 360, 40))
        font = QtGui.QFont("Segoe UI", 16, QtGui.QFont.Bold)
        self.label_title.setFont(font)
        self.label_title.setStyleSheet("color: #00ffcc;")
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)
        self.label_title.setText("ГЕНЕРАТОР ПАРОЛЕЙ")

        self.result_field = QtWidgets.QLineEdit(self.centralwidget)
        self.result_field.setGeometry(QtCore.QRect(30, 80, 340, 50))
        font_res = QtGui.QFont("Consolas", 14)
        self.result_field.setFont(font_res)
        self.result_field.setStyleSheet(
            "background-color: #2d2d44; border: 2px solid #00ffcc; border-radius: 10px; padding: 5px; color: #fff;")
        self.result_field.setAlignment(QtCore.Qt.AlignCenter)
        self.result_field.setReadOnly(True)
        self.result_field.setPlaceholderText("Здесь появится пароль")

        self.label_len = QtWidgets.QLabel(self.centralwidget)
        self.label_len.setGeometry(QtCore.QRect(40, 160, 150, 30))
        self.label_len.setText("Длина пароля:")

        self.spin_length = QtWidgets.QSpinBox(self.centralwidget)
        self.spin_length.setGeometry(QtCore.QRect(250, 160, 110, 30))
        self.spin_length.setRange(6, 32)
        self.spin_length.setValue(12)
        self.spin_length.setStyleSheet(
            "background-color: #2d2d44; border: 1px solid #555; border-radius: 5px; padding-left: 10px;")

        checkbox_style = "QCheckBox { font-size: 13px; } QCheckBox::indicator { width: 18px; height: 18px; }"

        self.chk_digits = QtWidgets.QCheckBox(self.centralwidget)
        self.chk_digits.setGeometry(QtCore.QRect(40, 210, 320, 30))
        self.chk_digits.setText("Включить цифры (0-9)")
        self.chk_digits.setChecked(True)
        self.chk_digits.setStyleSheet(checkbox_style)

        self.chk_upper = QtWidgets.QCheckBox(self.centralwidget)
        self.chk_upper.setGeometry(QtCore.QRect(40, 250, 320, 30))
        self.chk_upper.setText("Включить заглавные буквы (A-Z)")
        self.chk_upper.setChecked(True)
        self.chk_upper.setStyleSheet(checkbox_style)

        self.chk_symbols = QtWidgets.QCheckBox(self.centralwidget)
        self.chk_symbols.setGeometry(QtCore.QRect(40, 290, 320, 30))
        self.chk_symbols.setText("Включить спецсимволы (!@#$%)")
        self.chk_symbols.setChecked(False)
        self.chk_symbols.setStyleSheet(checkbox_style)

        self.btn_generate = QtWidgets.QPushButton(self.centralwidget)
        self.btn_generate.setGeometry(QtCore.QRect(30, 350, 340, 45))
        self.btn_generate.setStyleSheet(
            "QPushButton { background-color: #00ffcc; color: #1e1e2f; font-weight: bold; font-size: 14px; border-radius: 10px; }"
            "QPushButton:hover { background-color: #00ccaa; }"
            "QPushButton:pressed { background-color: #009988; }"
        )
        self.btn_generate.setText("СГЕНЕРИРОВАТЬ ПАРОЛЬ")

        self.btn_copy = QtWidgets.QPushButton(self.centralwidget)
        self.btn_copy.setGeometry(QtCore.QRect(30, 410, 340, 45))
        self.btn_copy.setStyleSheet(
            "QPushButton { background-color: #2d2d44; color: #ffffff; font-size: 13px; border: 1px solid #555; border-radius: 10px; }"
            "QPushButton:hover { background-color: #3d3d5c; border-color: #00ffcc; }"
        )
        self.btn_copy.setText("Скопировать в буфер обмена")

        self.status_label = QtWidgets.QLabel(self.centralwidget)
        self.status_label.setGeometry(QtCore.QRect(30, 475, 340, 25))
        self.status_label.setStyleSheet("color: #888; font-size: 11px;")
        self.status_label.setAlignment(QtCore.Qt.AlignCenter)

        MainWindow.setCentralWidget(self.centralwidget)


class PasswordApp(QtWidgets.QMainWindow):
    def __init__(self):
        super(PasswordApp, self).__init__()
        self.ui = Ui_PasswordGenerator()
        self.ui.setupUi(self)
        self.setWindowTitle("Генератор безопасных паролей")

        self.ui.btn_generate.clicked.connect(self.generate_password)
        self.ui.btn_copy.clicked.connect(self.copy_to_clipboard)

    def generate_password(self):
        char_pool = string.ascii_lowercase

        if self.ui.chk_upper.isChecked():
            char_pool += string.ascii_uppercase
        if self.ui.chk_digits.isChecked():
            char_pool += string.digits
        if self.ui.chk_symbols.isChecked():
            char_pool += "!@#$%^&*()_+-=[]{}|;:,.<>?"

        length = self.ui.spin_length.value()

        password = "".join(random.choice(char_pool) for _ in range(length))

        self.ui.result_field.setText(password)
        self.ui.status_label.setText("Пароль успешно создан!")
        self.ui.status_label.setStyleSheet("color: #00ffcc; font-size: 11px;")

    def copy_to_clipboard(self):
        text = self.ui.result_field.text()
        if text:
            clipboard = QtWidgets.QApplication.clipboard()
            clipboard.setText(text)
            self.ui.status_label.setText("Скопировано! Теперь можно вставить через Ctrl+V")
            self.ui.status_label.setStyleSheet("color: #ffcc00; font-size: 11px;")
        else:
            self.ui.status_label.setText("Сначала сгенерируйте пароль!")
            self.ui.status_label.setStyleSheet("color: #ff5b5d; font-size: 11px;")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = PasswordApp()
    window.show()
    sys.exit(app.exec_())
