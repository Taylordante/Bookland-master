from django.shortcuts import render
from .models import Contact
from django.contrib import messages

# Create your views here.
def mainpage(request):
    return render(request, 'begin/index.html')

def home(request):
    return render(request, 'begin/base.html')

def aboutus(request):
    return render(request, 'begin/about-us.html')

# CHANGED: Renamed to register_view to match your urls.py
def register_view(request):
    return render(request, 'register/register.html')

def service(request):
    return render(request, 'begin/service.html')

def contact(request):
    if request.method == 'POST':
        # Safer way to get POST data using .get() to avoid MultiValueDictKeyError
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        content = request.POST.get('content', '')

        # Basic Validation Logic
        if len(name) < 1 or len(email) < 3 or len(phone) < 5 or len(content) == 0:
            messages.error(request, 'Please fill the form correctly')
        else:
            # Create and save the contact object
            new_contact = Contact(name=name, email=email, phone=phone, content=content)
            new_contact.save()
            messages.success(request, 'Your message has been successfully sent')

    return render(request, 'begin/contact.html')