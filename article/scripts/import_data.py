from article.models import Article 
def run():
    for i in range(5,13):
        article = Article()
        article.title = "Article N #%d" % i 
        article.desc = "description article N #%d" % i 
        article.image = "http://default" 
        article.save()
print("Operation reussie")