from django.shortcuts import render,redirect
from django.contrib import messages
# from django.contrib.auth import authenticate,login
from django.contrib.auth.models import User

# Create your views here.
def compte_view(request):
    if request.method== "POST":
      username = request.POST["username"]
      password = request.POST["password"]
      email = request.POST["email"]
      user1  = User.objects.create_user(username=username,password=password,email=email)
      if user1 is not None:
       return redirect("compte_view")
      else:
        messages.ERROR(request,"creation de compte echouée")
        return render(request,"compte/compte.html")
    
        
    return render(request,"compte/compte.html")

def logout_view(request):
    
    return redirect(request,"login/login.html")
