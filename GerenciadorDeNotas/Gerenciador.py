import json
from pathlib import Path
from datetime import datetime


class GerenciadorNotas:

    def __init__( self, arquivo='notas.json' ):
        self.arquivo = Path(__file__).parent / arquivo


    def CarregarNotas( self ):

        if not self.arquivo.exists():
            return []


        with open( self.arquivo, 'r', encoding='utf-8' ) as f:
            return json.load( f )


    def SalvarNotas( self, notas ):

        with open( self.arquivo, 'w', encoding='utf-8' ) as f:
            json.dump( notas, f, indent=4, ensure_ascii=False )


    def GerarId( self, notas ):

        if not notas:
            return 1
        return max( nota[ 'id' ] for nota in notas ) + 1


    def CriarNota( self, titulo, conteudo ):
        notas = self.CarregarNotas()

        novaNota = {
            'id': self.GerarId( notas ),
            'titulo': titulo,
            'data': datetime.now().strftime( '%Y-%m-%d %H:%M' ),
            'conteudo': conteudo
        }

        notas.append( novaNota )
        self.SalvarNotas( notas )


    def ListarNotas( self ):

        notas = self.CarregarNotas()

        print( 'Notas carregadas: ', notas )
        return notas if notas else []


    def BuscarNota( self, idNota ):
        notas = self.CarregarNotas()

        for nota in notas:
            if nota[ 'id' ] == idNota:
                return nota

        return None


    def EditarNota( self, idNota, novoTitulo, novoConteudo ):
        notas = self.CarregarNotas()

        for nota in notas:
            if nota[ 'id' ] == idNota:
                nota[ 'titulo' ] = novoTitulo
                nota[ 'conteudo' ] = novoConteudo

                self.SalvarNotas( notas )
                return True
            
        return False


    def ExcluirNota( self, idNota ):
        notas = self.CarregarNotas()

        novasNotas = [ nota for nota in notas if nota[ 'id' ] != idNota ]

        if len( novasNotas ) == len( notas ):
            return False

        self.SalvarNotas( novasNotas )
        return True
    
