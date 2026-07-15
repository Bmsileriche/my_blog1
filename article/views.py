from django.shortcuts import render,redirect
from article.models import Article
from categorie.models import Categorie
from django.contrib.auth import logout


# Create your views here.
def  home(request):
    article = Article.objects.all().order_by("id")
    # context  = {'article':article}
    return render(request,'article/index.html',{'article':article})

def detail(request,id):
     article = Article.objects.get(id=id)
    #  recupere la categorie
     categorie = article.categorie
    #  donne moi tous les articles dont la categorie est categorie(technologie)
     article_en_rerlation=Article.objects.filter(categorie=categorie)
     
     return render(request,'article/detail.html',{'article':article,'aer':article_en_rerlation})
    #  rechercher un article par son id
def search(request):
     query = request.GET['recherche']
     liste_article=Article.objects.filter(title__icontains=query)
    
     return  render(request,"article/search.html",{"liste_article":liste_article})
def logout_view(request):
    logout(request)
    
    
    return redirect("login_view")
     

