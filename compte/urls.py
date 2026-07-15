from django.urls import path
from compte import views
urlpatterns = [
   path('',views.compte_view,name="compte_view"),
]