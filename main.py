import sys
from PySide6.QtWidgets import QApplication

from GerenciadorDeNotas.Gerenciador import GerenciadorNotas
from Telas.TelaPrincipal import TelaPrincipal


app = QApplication( sys.argv )

gerenciador = GerenciadorNotas()

janela = TelaPrincipal( gerenciador )
janela.show()

sys.exit( app.exec() )
