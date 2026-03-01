from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'index.html')

def starter(request):
    return render(request,'starter-page.html')

def error(request):
    return render(request,'404.html')

def about(request):
    return render(request,'about.html')

def agents(request):
    return render(request,'agents.html')

def agentprofile(request):
    return render(request,'agent-profile.html')

def blog(request):
    return render(request,'blog.html')

def blogdetails(request):
    return render(request,'blog-details.html')

def contact(request):
    return render(request,'contact.html')

def privacy(request):
    return render(request,'privacy.html')

def properties(request):
    return render(request,'properties.html')

def propertydetails(request):
    return render(request,'properties-details.html')

def services(request):
    return render(request,'services.html')

def servicedetails(request):
    return render(request,'service-details.html')

def terms(request):
    return render(request,'terms.html')

def error_404(request):
    return render(request, '404.html')