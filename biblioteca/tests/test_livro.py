from django.test import SimpleTestCase, TestCase
from biblioteca.models import Autor, Editora, Livro

class LivroTest(SimpleTestCase):
    def test_dados_validos_deve_criar_livro(self):        
        #Arrange + Act
        livro = Livro(
                    titulo='Titulo', 
                    paginas=50, 
                    genero='Romance',
                    editora=Editora(nome='Editora'),
                    autor=Autor(nome='Machado de Assis'))        
        #Assert
        self.assertEqual(livro.titulo, 'Titulo')
        self.assertEqual(livro.paginas, 50)
        self.assertEqual(livro.genero, 'Romance')
        self.assertEqual(livro.autor.nome, 'Machado de Assis')
        self.assertEqual(livro.editora.nome, 'Editora')

    def test_dados_validos_deve_criar_livro(self):     
        #Arrange + Act
        livro = Livro(titulo='Titulo', 
                      paginas=50, 
                      genero='Romance',
                      editora=Editora(nome='Editora'),
                      autor=Autor(nome='Machado de Assis'))
        
        #Assert
        self.assertEqual(livro.titulo, 'Titulo')
        self.assertEqual(livro.paginas, 50)
        self.assertEqual(livro.genero, 'Romance')
        self.assertEqual(livro.autor.nome, 'Machado de Assis')
        self.assertEqual(livro.editora.nome, 'Editora')