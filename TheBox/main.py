import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from database.ui.login import Login

app = QApplication(sys.argv)
window = Login()
window.show()

app.exec()
