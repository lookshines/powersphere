from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import ContactForm
from decouple import config, Csv

# Create your views here.

def handle_contact_form(request):
    """
    Handles contact form processing and email sending.
    Returns a tuple: (form instance, success boolean)
    """
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        message = form.save()
        
        # Send email notification
        send_mail(
            subject=f"New Contact Message from {message.fullname}",
            message=(
                f"Name: {message.fullname}\n"
                f"Email: {message.email}\n"
                f"Phone: {message.phone}\n"
                f"Request: {message.subject}\n"
                f"Message: {message.message}"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=config("RECIPIENT_LIST", cast=Csv()),  # Change this
            fail_silently=False,
        )
        messages.success(request, "Thank you! Your message has been sent successfully.")
        form1 = ContactForm()
        return True
    return False

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about-us.html')

def contact(request):
    if request.method == 'POST':
        success = handle_contact_form(request)
        if success:
            return redirect('contact')
        
    form = ContactForm()
    context = {
        'form': form,
    }
    
    return render(request, 'contact-us.html', context)

def services(request):
    return render(request, 'services.html')