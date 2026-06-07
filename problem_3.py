from PyQt5.QtWidgets import (
    QApplication, QWidget, QLineEdit, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout
)

# Ushbu o'zgaruvchini dasturingizning eng yuqori qismiga qo'yib, 
# keyin self.setStyleSheet(Dizayn_Stili) deb oynaga qo'llashingiz mumkin.
lineedit_style="""
    QLineEdit {
        background-color: #ffffff;
        border: 2px solid #e2e8f0;
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 18px;
        color: #1a202c;
    }
    
    /* Kursor ichiga kirganda (Aktiv holatda) */
    QLineEdit:focus {
        border: 2px solid #3182ce; /* Aktiv bo'lganda ko'k hoshiya */
        background-color: #fff;
    }

    
"""
Dizayn_Stili = """
    /* 1. Umumiy Oyna foni va shrifti */
    QWidget {
        background-color: #f8f9fa;
        font-family: 'Segoe UI', Helvetica, Arial, sans-serif;
        color: #2d3748;
    }

    /* 2. Sarlavhalar va Matnlar (QLabel) */
    QLabel {
        font-size: 18px;
        font-weight: 500;
        color: #4a5568;
        margin-bottom: 2px;
    }
    
    /* Lavozim chiqadigan asosiy natija labeli uchun maxsus uslub */
    QLabel#natija_label {
        font-size: 18px;
        font-weight: bold;
        color: #2b6cb0; /* Chiroyli ko'k rang */
        padding: 10px;
        background-color: #ebf8ff;
        border: 1px dashed #bee3f8;
        border-radius: 6px;
    }

    /* Tugmalar (QPushButton) */
    QPushButton {
        font-size: 18px;
        font-weight: 600;
        padding: 10px 15px;
        border-radius: 6px;
        border: none;
        color: white;
    }
    /* Lavozimni aniqlash (Qidiruv) tugmasi uchun (Ko'k rang) */
    QPushButton#qidiruv_btn {
        background-color: #3182ce;
    }
    QPushButton#qidiruv_btn:hover {
        background-color: #2b6cb0;
    }
    QPushButton#qidiruv_btn:pressed {
        background-color: #2c5282;
    }

    /* Yangi xodim qo'shish tugmasi uchun (Yashil rang) */
    QPushButton#qoshish_btn {
        background-color: #38a169;
        margin-top: 10px;
    }
    QPushButton#qoshish_btn:hover {
        background-color: #2f855a;
    }
    QPushButton#qoshish_btn:pressed {
        background-color: #22543d;
    }
"""
ofis_xodimlari = {
    "Dilshod": "Direktor",
    "Aziza": "Hisobchi",
    "Sardor": "Tizim administratori",
    "Malika": "HR menejer",
    "Jasur": "Dasturchi",
    "Madina": "Kotiba",
    "Anvar": "Logist",
    "Zilola": "Marketolog",
    "Farruh": "Xavfsizlik xodimi",
    "Nigora": "Mijozlar bilan ishlash menejeri"
}
class Add_employee(QWidget):
    def __init__(self, main_win):
        super().__init__()
        self.main_win=main_win
        self.setStyleSheet(Dizayn_Stili)
        self.vbox=QVBoxLayout()
        self.setFixedSize(300,250)
        self.setStyleSheet("""
        background-color: #f8f9fa;
        font-family: 'Segoe UI', Helvetica, Arial, sans-serif;
        color: #2d3748;
        """)

        self.label1=QLabel()
        self.label1.setText("Hodimning ismini kiriting: ")
        self.label1.setStyleSheet("""
        font-size: 16px;
        font-weight: bold;
        color: #2b6cb0; /* Chiroyli ko'k rang */
        padding: 10px;
        background-color: #ebf8ff;
        border: 1px dashed #bee3f8;
        border-radius: 6px;
        """)

        self.vbox.addWidget(self.label1)

        self.input1=QLineEdit()
        self.input1.setPlaceholderText("...")
        self.input1.setStyleSheet(lineedit_style)
        self.vbox.addWidget(self.input1)

        self.label2=QLabel()
        self.label2.setText("Lavozimni kiriting: ")
        self.label2.setStyleSheet("""
        font-size: 18px;
        font-weight: bold;
        color: #2b6cb0; /* Chiroyli ko'k rang */
        padding: 10px;
        background-color: #ebf8ff;
        border: 1px dashed #bee3f8;
        border-radius: 6px;
        """)

        self.vbox.addWidget(self.label2)
        
        
        self.input2=QLineEdit()
        self.input2.setPlaceholderText("...")
        self.input2.setStyleSheet(lineedit_style)
        self.vbox.addWidget(self.input2)

        self.done_btn=QPushButton("Done")
        self.done_btn.setObjectName("qoshish_btn")
        self.done_btn.clicked.connect(self.add_employee)
        self.vbox.addWidget(self.done_btn)

        self.setLayout(self.vbox)
        
    def add_employee(self):
        a=self.input1.text()
        b=self.input2.text()
        if a and b:
            ofis_xodimlari[a]=b
            self.input1.clear()
            self.input2.clear()
            self.back()
    
    def back(self):
        self.main_win.show()
        self.hide()
        

class Collegue(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(Dizayn_Stili)
        self.setWindowTitle("Ofis xodimlari")
        self.resize(400, 275)

        self.employee=ofis_xodimlari
        self.vbox=QVBoxLayout()

        self.input=QLineEdit()
        self.input.setPlaceholderText("Ism kiriting: ")
        self.vbox.addWidget(self.input)

        self.show_level=QLabel("")
        self.show_level.setObjectName("natija_label")
        self.vbox.addWidget(self.show_level)

        self.search_btn=QPushButton("Qidirish")
        self.search_btn.setObjectName("qidiruv_btn")
        self.search_btn.clicked.connect(self.employee_level)
        self.vbox.addWidget(self.search_btn)


        self.add_btn=QPushButton("Hodim Qo'shish")
        self.add_btn.setObjectName("qoshish_btn")
        self.add_btn.clicked.connect(self.add_employee)
        self.vbox.addWidget(self.add_btn)

        self.setLayout(self.vbox)

    def employee_level(self):
        a=self.input.text()
        b=self.employee.get(a, "Bunday xodim yo'q")
        self.show_level.setText(b)

    def add_employee(self):
        self.win2=Add_employee(self)
        self.win2.show()
        self.hide()


app=QApplication([])
win=Collegue()
win.show()
app.exec_()

