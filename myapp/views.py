from django.shortcuts import render,redirect
from .models import *

# Create your views here.
def registerpage(request):
    return render(request,"login-register.html")

def loginpage(request):
    return render(request,"login.html")

def registeruser(request):
    if request.method == "POST":
        name = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        print(name)
        print(email)
        print(password)

        if user.objects.filter(email=email).exists():
            print("Account already exists.")
            return redirect(registerpage)

        insertuser = user(name=name,email=email,password=password)
        insertuser.save()

        return render(request,"login.html")
    return render(request,"login-register.html")

def verifyuser(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        try:
            userdata = user.objects.get(email=email,password=password)
            request.session["login_id"] = userdata.id
            request.session["login_name"] =userdata.username
            request.session["login_email"] = userdata.email
            request.session.save()
            print("LogIn Successfull")
            return redirect(index)
        except:
            print("Invalid Details")
            pass
    return render(request,"login.html")

def logout(request):
    try:
        del request.session["login_id"]
        del request.session["login_name"]
        del request.session["login_email"]
        print("LogOut Successful !")
        return redirect(loginpage)
    except:
        print("Some error occured")
        pass

def index(request):
    return render(request,"index.html")