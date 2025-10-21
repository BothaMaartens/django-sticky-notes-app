# ********* M06T04 – Django – Sticky Notes Application Part 1 *********

# ************************** Practical Task ***************************

# **************************** views.py *******************************
# This file contains all imports and coding for the views of the
# Sticky Notes application, implementing CRUD operations using Django's
# class-based views.

from django.urls import reverse_lazy
from django.views.generic import (
    ListView, 
    DetailView, 
    CreateView, 
    UpdateView, 
    DeleteView
)
from .models import Note
from .forms import NoteForm

# --- READ Operations ---

class NoteListView(ListView):
    """
    Handles the 'Read' (List) functionality.
    Displays a list of all sticky notes.
    """
    model = Note
    template_name = 'notes/note_list.html'
    context_object_name = 'notes'
    # Ordering is already defined in the Note model's Meta class.

class NoteDetailView(DetailView):
    """
    Handles the 'Read' (Detail) functionality.
    Displays the full content of a single sticky note.
    """
    model = Note
    template_name = 'notes/note_detail.html'
    # The object is passed to the template as 'note' by default.

# --- CREATE Operation ---

class NoteCreateView(CreateView):
    """
    Handles the 'Create' functionality.
    Renders the NoteForm and saves a new Note object upon successful POST.
    """
    model = Note
    form_class = NoteForm # Uses the form we defined in forms.py
    template_name = 'notes/note_form.html'
    # The view automatically redirects to get_absolute_url() defined in
    # the Note model.

# --- UPDATE Operation ---

class NoteUpdateView(UpdateView):
    """
    Handles the 'Update' functionality.
    Renders the NoteForm pre-filled with existing data and saves changes 
    upon POST.
    """
    model = Note
    form_class = NoteForm
    template_name = 'notes/note_form.html'
    # The view automatically redirects to get_absolute_url() defined in 
    # the Note model.

# --- DELETE Operation ---

class NoteDeleteView(DeleteView):
    """
    Handles the 'Delete' functionality.
    Renders a confirmation page and deletes the Note object upon POST
    confirmation.
    """
    model = Note
    template_name = 'notes/note_delete.html'
    # Use reverse_lazy to ensure the URL is available before the view loads
    success_url = reverse_lazy('note_list')