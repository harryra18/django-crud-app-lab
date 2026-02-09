from django.db import models
from django.urls import reverse

RATINGS = (
    (1, '⭐'),
    (2, '⭐⭐'),
    (3, '⭐⭐⭐'),
    (4, '⭐⭐⭐⭐'),
    (5, '⭐⭐⭐⭐⭐'),
)

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    bought_date = models.DateField()
    rating = models.IntegerField(choices=RATINGS)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('books_detail', kwargs={'pk': self.id})
