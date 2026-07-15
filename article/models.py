from django.db import models
from categorie.models import Categorie 
from django.contrib.auth.models import User


class Article(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.CASCADE,
        related_name="articles"
    )

    title = models.CharField(max_length=50)
    desc = models.TextField()
    image = models.ImageField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title
    
   
    

