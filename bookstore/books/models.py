from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    authors = models.ManyToManyField(Author, related_name='books')
    longDescription = models.TextField()
    thumbnailUrl = models.URLField()

    def __str__(self):
        return f'{self.id} {self.title}'

class Review(models.Model):
    body = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews', null=True)

    def __str__(self):
        return f'{self.id} {self.body}'

