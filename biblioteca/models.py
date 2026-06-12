from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=100, blank=False, null=False)
    def __str__(self):
        return self.nome

class Editora(models.Model):
    nome = models.CharField(max_length=100, blank=False, null=False)
    def __str__(self):
        return self.nome
    
class Livro(models.Model):
    titulo = models.CharField(max_length=50, blank=False, null=False)
    paginas = models.IntegerField()
    genero = models.CharField(max_length=100, blank=False, null=False)
    editora = models.ForeignKey(Editora, on_delete=models.CASCADE, related_name='livros')
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='livros')

    def __str__(self):
        return self.titulo

