from PyQt6.QtWidgets import *
from database.database import login_user
from database.ui.register import Register
from database.ui.dashboard import Dashboard


class Login(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.resize(600,600)
        layout = QVBoxLayout()
       
       #------------------------------username and password fields-------------------------------#


        self.user = QLineEdit()
        self.user.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        login_button = QPushButton("Login")
        register_button = QPushButton("Register")

        login_button.clicked.connect(self.login)
        register_button.clicked.connect(self.open_register)

        #--------------------------------------add widgets to layout------------------------------#

        layout.addWidget(self.user)
        layout.addWidget(self.password)
        layout.addWidget(login_button)
        layout.addWidget(register_button)
        self.setLayout(layout)

        #--------------------------------------functions-----------------------------------------#

    def open_register(self):
        self.register_window = Register()
        self.register_window.show()

    def login(self):
        user = self.user.text()
        password = self.password.text()

        data = login_user(user,password)

        if data :
            QMessageBox.information( self,"Success","Login successful" )
            
            self.dashboard_window = Dashboard(user)
            self.dashboard_window.show()
            self.close()

            

        else :
            QMessageBox.warning( self,"Error","Invalid username or password" )