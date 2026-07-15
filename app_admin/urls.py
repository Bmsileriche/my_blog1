from django.urls import path
from app_admin import views
urlpatterns =[
    path('tableau_bord',views.tableau_bord, name='tableau_bord'),
    path('user_article',views.user_article, name='user_article'),
    path('Ajouter_Article',views.Ajouter_Article.as_view(), name='Ajouter_Article'),
    path('Modifier_Article/<int:pk>',views.Modifier_Article.as_view(), name='Modifier_Article'),
    # path('Delete_Article/<int:pk>',views.Delete_Article.as_view(), name='Delete_Article'),
    path('Supprimer_Article/<int:id>',views.Supprimer_Article, name='Supprimer_Article'),
]