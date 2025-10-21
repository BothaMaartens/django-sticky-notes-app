# ********* M06T04 – Django – Sticky Notes Application Part 1 *********

# ************************** Practical Task ***************************

# **************************** forms.py *******************************
# This file contains all imports and coding for the forms of the
# Sticky Notes application, specifically a ModelForm for creating and
# updating sticky notes.

from django import forms
from .models import Note

class NoteForm(forms.ModelForm):
    """
    ModelForm for the Note model. 
    It facilitates both creation and updating of sticky notes.
    """
    class Meta:
        # Specifies the model this form is based on
        model = Note
        
        # Specifies the fields from the model that should be included in 
        # the form
        fields = ['title', 'content']
        
        # Custom widgets for styling and accessibility 
        # (using Bootstrap classes)
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control form-control-lg', 
                'placeholder': 'A concise title for your note',
                'aria-label': 'Note Title'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 8, 
                'placeholder': 'Write your full note content here...',
                'aria-label': 'Note Content'
            }),
        }
        
    def __init__(self, *args, **kwargs):
        """
        Optional: Customize initialization if needed (e.g., setting 
        initial data or field properties)
        Here we ensure all fields are required by default 
        (as per model definition).
        """
        super().__init__(*args, **kwargs)
        # We can add more specific validation or help text here if necessary
        self.fields['title'].help_text = 'Keep the title brief ' \
        '(max 100 characters).'
        self.fields['content'].help_text = 'The main body of your sticky note.'