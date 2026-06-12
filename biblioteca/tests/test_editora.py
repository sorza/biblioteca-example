from django.db import IntegrityError
from django.test import TestCase
from django.core.exceptions import ValidationError
from biblioteca.models import Editora

class EditoraTest(TestCase):    
    # TESTES DE FULL CLEAN    
    def test_dados_validos_deve_criar_editora(self):       
        #Arrange + Act
        editora = Editora(nome='Abril')

        ##Assert
        self.assertEqual(editora.nome, 'Abril')

    def test_editora_nome_vazio_deve_falhar_full_clean(self):
    #Arrange + act
        editora = Editora(nome='')
        with self.assertRaises(ValidationError):
            editora.full_clean()

    def test_editora_nome_none_deve_falhar_full_clean(self):
    #arrange + act
        editora = Editora(nome= None)
        with self.assertRaises(ValidationError):
            editora.full_clean()

    def test_editora_maior_100_deve_falhar_full_clean(self):
        nomeGrande ='a' *101
        editora = Editora (nome = nomeGrande )
        # assert 
        with self.assertRaises(ValidationError):
            editora.full_clean()                

    ## CRIAR EDITORA
    def test_criar_editora_deve_da_certo(self):
        nome = 'Arqueiro'
        Editora.objects.create(nome = nome)
        editoras = Editora.objects.all()
        self.assertEqual(editoras.count(), 1)

    ## REMOVER EDITORA
    def test_remover_editora_deve_ser_removida(self):
        nome ='Anna Carey'
        Editora.objects.create(nome = nome)
        editoras = Editora.objects.all()
        self.assertEqual(editoras.count(), 1)
        editora = Editora.objects.get(nome = 'Anna Carey')
        editora.delete()
        editoras = Editora.objects.all()
        self.assertEqual(editoras.count(), 0)

    ## ATUALIZAR EDITORA
    def test_atualizar_editora_deve_ser_atualizada(self):
        Editora.objects.create(nome ='Thomas Nelson')
        editora = Editora.objects.get(nome = 'Thomas Nelson')
        editora.nome = 'Thomas'
        editora.save()
        editora = Editora.objects.get (nome = 'Thomas')
        self.assertEqual(editora.nome, 'Thomas')
        self.assertEqual(Editora.objects.all().count(), 1)


    