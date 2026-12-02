from PyQt6 import *
from PyQt6.QtWidgets import *
from database.database import add_person
from database.ui.view_person import ViewPeople

import os
import shutil




class Dashboard(QWidget):
    def __init__(self,username):
        super().__init__()
        self.setWindowTitle("TheHox")
        self.resize(400,400)

        layout = QVBoxLayout()

        ##welcome_label = QLabel(f"Welcome {username} to TheHox Dashboard")
        ##welcome_label.setStyleSheet("font-size: 20px; font-weight: bold;")

        #--------------------------------------LAYOUT-----------------------------------------#
        logout_button = QPushButton("Logout")
        logout_button.clicked.connect(self.logout)


        view_people_button = QPushButton("View People")
        view_people_button.clicked.connect(self.load_people)

        

        upload_file_button = QPushButton("Upload File")
        upload_file_button.clicked.connect(self.upload_file)





        

        #------------------------------layout.addWidget(welcome_label)--------------------------------------#
        

        layout.addWidget(view_people_button)
        layout.addWidget(logout_button)
        layout.addWidget(upload_file_button)




        self.setLayout(layout)

        #--------------------------------------FUNCTIONS-----------------------------------------#

    def logout(self):
        self.close()


    def load_people(self):
        self.view_people_window = ViewPeople()
        self.view_people_window.show()


    def upload_file(self):
        file_paths,_ = QFileDialog.getOpenFileNames(self,"Select File")

        if not file_paths:
            return

        for file_path in file_paths:
            filename = os.path.basename(file_path)

        destination = ("storage/other/"+filename) 
        shutil.copy(file_path,destination)

        QMessageBox.information(self,"Success","Files uploaded successfully")

