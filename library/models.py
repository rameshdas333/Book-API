from django.db import models


    

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Author(models.Model):
    name = models.CharField(max_length=100)
    published_date = models.DateField()
    bio = models.TextField( blank=True)

    def __str__(self):
        return self.name
    
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    language = models.CharField(max_length=50)
    description = models.TextField(blank=True)  
    total_copies = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title
    


   