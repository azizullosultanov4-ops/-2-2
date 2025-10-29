from PyQt6.QtWidgets import(
QApplication, QMainWindow, QWidget, QLabel, QLineEdit, 
QSpinBox, QCheckBox, QComboBox, QTableWidget, QMessageBox, 
QPushButton, QTableWidgetItem, QVBoxLayout, QHBoxLayout, 
QStatusBar, 
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QRegularExpressionValidator, QPixmap
import sys


class LybraryApp(QMainWindow):
    def __init__(self):
        super().__init__()


        self.setWindowTitle("Моя бибилиотека ")
        self.resize(800, 500)


        central_widget = (QWidget)
        self.setCentralWidget(central_widget)
        root = QVBoxLayout(central_widget)
        root = QHBoxLayout(central_widget)

        self.status = QStatusBar()
        self.setStatusBar(self.status)

        self.name = QLineEdit()
        self.name.setPlaceholderText("Ведите название книги")

        reg = QRegularExpression(r"^[\p{L}\s\-]{2,40}$")
        self.name_edit.setValidator(QRegularExpressionValidator(reg))
        self.name_edit.textChanged.connect(self._on_name_changed)
        form.addRow("Имя:", self.name_edit)
