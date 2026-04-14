from django import forms
from .models import Window

class WindowForm(forms.ModelForm):
    class Meta:
        model = Window
        fields = '__all__'