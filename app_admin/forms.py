from  django import forms
from article.models import Article
class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title','categorie','desc','image']
        labels = {'title':'Titre','categorie':'categorie','desc':'Description'}
        widgets = {
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'categorie':forms.Select(attrs={'class':'form-control'}),
            'desc':forms.Textarea(attrs={'class':'form-control','row':5}),
        }