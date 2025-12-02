# from .models import Todo
# from django import forms

# class TodoForm(forms.ModelForm):
#     class Meta:
#         model = Todo
#         fields = ['title', 'description', 'date_completed']

from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'date_completed']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'border border-blue-600 rounded p-2 w-full'
            }),
            'description': forms.Textarea(attrs={
                'class': 'border border-blue-600 rounded p-2 w-full'
            }),
            'date_completed': forms.DateInput(attrs={
                'type': 'date',
                'class': 'border border-blue-600 rounded p-2 w-full'
            }),
        }
