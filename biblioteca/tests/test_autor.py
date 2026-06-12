from django.db import IntegrityError
from django.test import TestCase
from django.core.exceptions import ValidationError
from biblioteca.models import Autor

class AutorTest(TestCase):
    def test_dados_validos_deve_criar_autor(self):       
            #Arrange + Act
            autor = Autor(nome='Alexandre')

            ##Assert
            self.assertEqual(autor.nome, 'Alexandre')
    
    def test_dados_validos_deve_criar_autor(self):       
        #Arrange + Act
        autor = Autor(nome='Alexandre')

        ##Assert
        self.assertEqual(autor.nome, 'Alexandre')

    def test_nome_vazio_nao_deve_criar_autor(self):
        #Arrange + Act    
        autor = Autor(nome='')

        #Assert
        with self.assertRaises(ValidationError):
            autor.full_clean()
    
    def test_autor_nome_none_deve_falhar_full_clean(self):
        #Arrange + Act
        autor = Autor(nome=None)

        with self.assertRaises(ValidationError):
            autor.full_clean()

    def test_autor_nome_100_char_deve_falhar_full_clean(self):
        #Arrange + Act
        autor = Autor(nome='00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000')

        #Assert
        with self.assertRaises(ValidationError):
            autor.full_clean()
    
    def test_autor_nome_none_deve_falhar_no_save(self):
        autor = Autor(nome=None)
        with self.assertRaises(IntegrityError):
            autor.save()
    
    def test_autor_valido_deve_persistir_no_banco(self):
        Autor.objects.create(nome='Machado de Assis')
        autores = Autor.objects.all()
        self.assertEqual(autores.count(), 1) 
    
    def test_autor_removido_do_banco(self):
        Autor.objects.create(nome='Machado de Assis')
        autor = Autor.objects.get(pk=1)
        autores = Autor.objects.all()
        self.assertEqual(autores.count(), 1)
        autor.delete()
        autores = Autor.objects.all()
        self.assertEqual(autores.count(), 0) 
    
    def test_autor_atualizado_no_banco(self):
        Autor.objects.create(nome='Caio')
        autor = Autor.objects.get(nome='Caio')
        self.assertEqual(autor.nome, 'Caio')
        autor.nome = 'caio'
        autor.save()
        self.assertEqual(autor.nome, 'caio')

    