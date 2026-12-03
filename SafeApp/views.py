from django.shortcuts import render, redirect

# Create your views here.
def index(request):
    return render(request, 'index.html')

def homepage(request):
    return render(request, 'homepage.html')
    
def login(request):
    if request.method == "POST":
        return redirect('homepage')
    
    return render(request, 'signin.html')
    
def register(request):
    if request.method == "POST":
        return redirect('homepage')
    return render(request, 'register.html')
    
def signout(request):
    return render(request, 'index.html')
