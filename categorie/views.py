from django.shortcuts import render,redirect
from categorie.models import Categorie

# Create your views here.
# LISTE  DES CATEGORIE
def liste_categorie(request):
    if request.method == 'POST':
        Categorie.objects.create(
            nom=request.POST['nom']
        )
        return redirect('liste_categorie')

    categorie = Categorie.objects.all()
    return render(request, 'categorie/liste_categorie.html', {
        'categorie': categorie
    })