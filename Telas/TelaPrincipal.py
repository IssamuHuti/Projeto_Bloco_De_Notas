from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QTextEdit, QPushButton, QLabel,
    QListWidget, QLineEdit, QMessageBox
)


class TelaPrincipal( QWidget ):

    def __init__( self, gerenciador ):

        super().__init__()

        self.gerenciador = gerenciador
        self.Nota_Atual_Id = None

        self.setWindowTitle( 'Bloco de Notas' )
        self.resize( 700, 400 )

        Layout_Principal = QHBoxLayout()

        Layout_Esqueda = QVBoxLayout()

        self.Lista_Notas = QListWidget()
        self.Lista_Notas.itemClicked.connect( self.Tela_Carregar_Nota )

        self.Botao_Nova = QPushButton( 'Nova Nota ')
        self.Botao_Nova.clicked.connect( self.Nova_Nota )

        self.Botao_Excluir = QPushButton( 'Excluir Nota' )
        self.Botao_Excluir.clicked.connect( self.Excluir_Nota )

        self.Input_Busca = QLineEdit()
        self.Input_Busca.setPlaceholderText( "Buscar notas..." )
        self.Input_Busca.textChanged.connect( self.Filtrar_Notas )
        
        Layout_Esqueda.addWidget( self.Input_Busca )
        Layout_Esqueda.addWidget( self.Botao_Nova )
        Layout_Esqueda.addWidget( self.Botao_Excluir )
        Layout_Esqueda.addWidget( self.Lista_Notas )

        Layout_Direita = QVBoxLayout()

        self.Input_Titulo = QLineEdit()
        self.Input_Titulo.setPlaceholderText( 'Título da nota' )
        Layout_Direita.addWidget( self.Input_Titulo )

        self.texto = QTextEdit()
        Layout_Direita.addWidget( self.texto )

        self.Botao_Salvar = QPushButton( 'Salvar' )
        self.Botao_Salvar.clicked.connect( self.Tela_Salvar_Nota )
        Layout_Direita.addWidget( self.Botao_Salvar )

        Layout_Principal.addLayout( Layout_Esqueda, 2 )
        Layout_Principal.addLayout( Layout_Direita, 8 )

        self.setLayout( Layout_Principal )

        self.AtualizarLista()


    def AtualizarLista( self ):

        self.Lista_Notas.clear()
        notas = self.gerenciador.ListarNotas()

        if not notas:
            return False
        
        for nota in notas:
            self.Lista_Notas.addItem( f"{ nota[ 'titulo' ] }" )
        # self.Filtrar_Notas()


    def Tela_Carregar_Nota( self, item ):
        texto = item.text()
        Id_Nota = int( texto.split( ' - ' )[ 0 ] )

        nota = self.gerenciador.BuscarNota( Id_Nota )

        if nota:
            self.Nota_Atual_Id = Id_Nota
            self.Input_Titulo.setText( nota[ 'titulo' ] )
            self.texto.setText( nota[ 'conteudo' ] )
        
            self.texto.setFocus()


    def Tela_Salvar_Nota( self ):
        titulo = self.Input_Titulo.text()
        conteudo = self.texto.toPlainText()

        if not conteudo.strip() and not titulo.strip():
            return

        if self.Nota_Atual_Id is not None:
            self.gerenciador.EditarNota(
                self.Nota_Atual_Id,
                titulo,
                conteudo
            )
        else:
            self.gerenciador.CriarNota(
                titulo if titulo else 'Sem título',
                conteudo
            )

        print( 'Salvando...' )
        self.LimparCampos()
        self.AtualizarLista()


    def LimparCampos( self ):

        self.Nota_Atual_Id = None
        self.Input_Titulo.clear()
        self.texto.clear()


    def Nova_Nota( self ):
        self.LimparCampos()

    
    def Excluir_Nota(self):

        if not self.Nota_Atual_Id:
            return

        resposta = QMessageBox.question(
            self,
            'Confirmação',
            'Deseja realmente excluir esta nota?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if resposta == QMessageBox.StandardButton.Yes:
            sucesso = self.gerenciador.ExcluirNota(self.Nota_Atual_Id)

            if sucesso:
                self.LimparCampos()
                self.AtualizarLista()


    def Filtrar_Notas( self ):
        termo = self.Input_Busca.text().lower()

        self.Lista_Notas.clear()
        notas = self.gerenciador.ListarNotas()

        if not notas:
            return False

        for nota in notas:
            if ( termo in nota[ "titulo" ].lower() ) or ( termo in nota[ "conteudo" ].lower() ):
                self.Lista_Notas.addItem( f"{ nota[ 'titulo' ] }" )

