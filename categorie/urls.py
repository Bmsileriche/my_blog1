from django.urls import path
from categorie import views

urlpatterns = [
    path('',views.liste_categorie,name='liste_categorie'),
    
]