import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QGridLayout

class Calculadora(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculadora PyQt5")
        self.setGeometry(100, 100, 300, 400)
        self.crearUI()

    def crearUI(self):
        
        vbox = QVBoxLayout()
        self.setLayout(vbox)

        
        self.pantalla = QLineEdit()
        self.new_method(vbox)

     
        grid = QGridLayout()
        vbox.addLayout(grid)

        botones = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3),
        ]

        for texto, fila, col in botones:
            boton = QPushButton(texto)
            grid.addWidget(boton, fila, col)
            if texto == '=':
                boton.clicked.connect(self.calcular)
            else:
                boton.clicked.connect(lambda checked, t=texto: self.agregar_texto(t))

    def new_method(self, vbox):
        vbox.addWidget(self.pantalla)

    def agregar_texto(self, texto):
        self.pantalla.setText(self.pantalla.text() + texto)

    def calcular(self):
        try:
            resultado = str(eval(self.pantalla.text()))
            self.pantalla.setText(resultado)
        except:
            self.pantalla.setText("Error")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = Calculadora()
    ventana.show()
    sys.exit(app.exec_())
