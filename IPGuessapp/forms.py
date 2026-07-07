from django import forms
from .models import Guess

class GuessForm(forms.ModelForm):
    class Meta:
        model = Guess
        fields = '__all__'

        labels = {
            'ip': 'Input'
        }
        widgets = {
            'ip': forms.TextInput(attrs={'placeholder': 'Enter your text'})
        }