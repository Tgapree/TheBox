from PyQt6.QtWidgets import *
from database.database import register_user

class Register(QWidget):
    def __init__(self,):
        super().__init__()

        self.setWindowTitle("Register")

        self.resize(600,600)
        layout = QVBoxLayout()
        
        self.user = QLineEdit()
        self.user.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")

        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        self.name = QLineEdit()
        self.name.setPlaceholderText("Name")

        self.phone = QLineEdit()
        self.phone.setPlaceholderText("Phone")

        self.email = QLineEdit()
        self.email.setPlaceholderText("Email")

        

        button = QPushButton("Create Account")
        button.clicked.connect(self.create_user)

        layout.addWidget(self.user)

        layout.addWidget(self.password)

        layout.addWidget(self.name)
        layout.addWidget(self.phone)
        layout.addWidget(self.email)
        layout.addWidget(button)

        self.setLayout(layout)
        

    def create_user(self):
        username = self.user.text()
        password = self.password.text()
        name = self.name.text()
        phone = self.phone.text()
        email = self.email.text()

        if username == "" or password == "" or name == "" or phone == "" or email == "" :

            QMessageBox.warning( self,"Error","Fail all fieds" )

            return
        
        ok = register_user(username,password,name,phone,email)

        if ok :
            QMessageBox.information( self,"Success","Account created successfully" )

            self.close()

        else : 
            QMessageBox.warning( self,"Error","Username already exists" )