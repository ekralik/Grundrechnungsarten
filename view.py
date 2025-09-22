from PyQt5.QtWidgets import QMainWindow, QApplication, QSpinBox, QComboBox, QPushButton, QLabel, QStatusBar
from PyQt5 import uic

class View(QMainWindow):
    op1: QSpinBox
    op2: QSpinBox
    combobox: QComboBox
    pB_close: QPushButton
    pB_execute: QPushButton
    pb_reset: QPushButton
    erg: QLabel
    statusbar: QStatusBar

    def __init__(self):
        super().__init__()
        uic.loadUi("gui.ui", self)
        self.combobox.addItem("+")
        self.combobox.addItem("-")
        self.combobox.addItem("*")
        self.combobox.addItem("/")
    def reset(self)->None:
        self.combobox.setCurrentIndex(0)
        self.op1.setValue(0)
        self.op2.setValue(0)
        self.erg.setText("Noch kein Ergebnis")
        self.set_text_statusbar(
        "Bitte zwei Werte für die Operanden eingeben."
        "Einen Operator auswählen und mit Ausführen "
        "berechnen lassen.")
    def set_ergebnis(self, t: str)->None:
        self.erg.setText(t)
    def set_text_statusbar(self, t: str)->None:
        self.statusbar.showMessage(t)
    def get_op1(self)->int:
        return self.op1.value()
    def get_op2(self)->int:
        return self.op2.value()
    def get_operator(self)->str:
        return self.combobox.currentText()

if __name__ == '__main__':
    import sys
    app = QApplication([])
    v = View()
    v.show()
    sys.exit(app.exec())