import sys

from PyQt6.QtWidgets import QDialog, QApplication

from lapyout import Ui_Dialog


class MyForm(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.show()

    def szyfr_cezara(self):
        klucz = self.ui.kluczEdit.text()
        tekst_do_zaszyfrowania = self.ui.tekstEdit.text()




if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = MyForm()
    app.exec()