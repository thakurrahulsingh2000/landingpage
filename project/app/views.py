from django.shortcuts import render

# Create your views here.
def home(req):
    return render(req,'landing.html')

def forgot(req):
    return render(req,'forgot.html')

def signup(req):
    return render(req,'signup.html')

def login(req):
    return render(req,'login.html')