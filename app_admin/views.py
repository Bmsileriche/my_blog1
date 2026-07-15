from django.shortcuts import render,redirect
from django.views.generic.edit import UpdateView,CreateView,DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin ##permission 
from django.contrib.auth.decorators import login_required #permission
from article.models import Article
from app_admin.forms import ArticleForm
from django.urls import reverse_lazy

# Create your views here.
def tableau_bord(request):
    return render(request,'app_admin/tableau_bord.html')

# RECUPERER LES ACTICLES AFFICHER PAR L UTILISATEUR
@login_required
def user_article(request):
    # if not request.user.is_authenticated: ##code de recurité
    #     return redirect("login_view")
    list_articles = Article.objects.filter(user=request.user)
    return render(request,'app_admin/user_article.html',{"list_articles":list_articles})

# AJOUTER UN ARTICLE DES  CLASSES 

class Ajouter_Article(LoginRequiredMixin,CreateView):
    model = Article
    form_class = ArticleForm
    template_name = "app_admin/Ajouter_Article.html"
    success_url = reverse_lazy("user_article")
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

# MODIFIER UN ARTICLE 
class Modifier_Article(LoginRequiredMixin,UpdateView):
     model = Article
     form_class = ArticleForm
     template_name = "app_admin/Modifier_Article.html"
     success_url = reverse_lazy("user_article")

# SUPPRIMER UN ARTICLE 
def Supprimer_Article(request,id):
    article = Article.objects.get(id=id)
    article.delete()
    return redirect("user_article")
# SUPPRIMER UN ARTICLE AVEC LES CLASSES
# class Delete_Article(DeleteView):
#     model = Article
#     success_url= "user_article"
     
     
     