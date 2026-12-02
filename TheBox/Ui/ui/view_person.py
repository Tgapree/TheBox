from PyQt6.QtWidgets import *
from database.database import get_people,delete_person

class ViewPeople(QWidget):
    def __init__(self):
        super().__init__()
        self.table = QTableWidget()
        self.table.setColumnCount(4)

        self.delete_btn = QPushButton("Delete Selected")
        self.delete_btn.clicked.connect(self.delete_selected)

        layout = QVBoxLayout()
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Phone", "Email"])



        layout.addWidget(self.table)
        layout.addWidget(self.delete_btn)


        self.setLayout(layout)
        self.load_people()

    def load_people(self):
        people = get_people()
        self.table.clearContents()
        self.table.setRowCount(len(people))

        for row,person in enumerate(people):
            for column, data in enumerate(person):
                self.table.setItem(row, column, QTableWidgetItem(str(data)))


    def delete_selected(self):
        row = self.table.currentRow()
        if row < 0 :
            QMessageBox.warning(self,"Error","Please select a person to delete")
            return
        
        person_id = self.table.item(row,0).text()
        delete_person(person_id)
        QMessageBox.information(self,"Success","Person deleted successfully")
        
        
        self.load_people()


