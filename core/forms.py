from django import forms

from .models import ContactLead


class ContactLeadForm(forms.ModelForm):
    class Meta:
        model = ContactLead
        fields = ('name', 'contact', 'message')
