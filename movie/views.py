from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'movie/index.html')

def about(request):
    return render(request, 'movie/about.html')

def contact(request):
    return render(request, 'movie/contact.html')