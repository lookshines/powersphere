from django import forms
from .models import ContactMessages

class ContactForm(forms.ModelForm):
   
    class Meta:
        model = ContactMessages
        fields = ['fullname', 'email', 'phone', 'subject', 'message']
        widgets = {
            'fullname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'E-mail Address'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write your mesaage'}),     
        }
        
        labels= {
            'fullname': '', 
            'email': '', 
            'phone': '', 
            'subject': '', 
            'message': ''
        }
