from PyQt5.QtWidgets import (
    QApplication, QWidget, QComboBox, QVBoxLayout, QLabel
)

telefon_kitobi = {
            "Ali": "+998901234567",
            "Olim": "+998939876543",
            "Malika": "+998945554433",
            "Zilola": "+998991112233",
            "Jasur": "+998977778899",
            "Madina": "+998903332211",
            "Sardor": "+998914445566",
            "Guli": "+998932223344",
            "Anvar": "+998951110099",
            "Dilshod": "+998988887766"
        }
class TelefonKitobi(QWidget):
    def __init__(self):
        super().__init__()
        self.contacts=telefon_kitobi
        self.setWindowTitle("Telefon Kitobi")
        self.resize(300, 150)

        self.vbox=QVBoxLayout()

        self.label=QLabel()
        self.label.setText("Kontaktni tanlang: ")
        self.vbox.addWidget(self.label)

        self.combo=QComboBox()
        self.combo.addItems(self.contacts.keys())
        self.combo.currentTextChanged.connect(self.show_num)
        self.vbox.addWidget(self.combo)

        self.num_label=QLabel("")
        self.show_num()
        self.vbox.addWidget(self.num_label)

        self.setLayout(self.vbox)

    def show_num(self):
        a=self.combo.currentText()
        num=self.contacts.get(a, "Raqam topilmadi")
        self.num_label.setText(f"Telefon: {num}")

app=QApplication([])
win=TelefonKitobi()
win.show()
app.exec_()

