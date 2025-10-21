from django.urls import path
from .views import (
    NoteListView, 
    NoteDetailView, 
    NoteCreateView, 
    NoteUpdateView, 
    NoteDeleteView
)

urlpatterns = [
    # Path: /
    # View: Displays all notes
    path('', NoteListView.as_view(), name='note_list'), 
    
    # Path: /new/
    # View: Form to create a new note
    path('new/', NoteCreateView.as_view(), name='note_form'),
    
    # Path: /<note_id>/ 
    # View: Displays the detailed view of a single note
    path('<int:pk>/', NoteDetailView.as_view(), name='note_detail'), 
    
    # Path: /<note_id>/edit/
    # View: Form to update an existing note
    path('<int:pk>/edit/', NoteUpdateView.as_view(), name='note_form'),
    
    # Path: /<note_id>/delete/
    # View: Confirmation page to delete a note
    path('<int:pk>/delete/', NoteDeleteView.as_view(), name='note_delete'),
]
