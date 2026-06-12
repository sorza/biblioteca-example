from django.test import SimpleTestCase
from django.urls import reverse


class BibliocaTest(SimpleTestCase):
    
    def test_index_deve_estar_disponivel(self):
        resultado = self.client.get('/')
        self.assertEqual(resultado.status_code, 200)

    def test_template_index_correto(self):
        resultado = self.client.get(reverse('index'))
        self.assertTemplateUsed(resultado, 'biblioteca/index.html')

    def test_template_index_contain_boas_vindas(self):
        resultado = self.client.get(reverse('index'))
        self.assertContains(resultado, '<h1>Seja bem vindo(a) à Biblioteca!</h1>')

    
    