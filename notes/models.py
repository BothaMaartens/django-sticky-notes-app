# ********* M06T04 – Django – Sticky Notes Application Part 1 *********

# ************************** Practical Task ***************************

# **************************** models.py ******************************

# This file contains all imports and coding for the models of the
# Sticky Notes application.

from django.db import models
from django.urls import reverse

class Note(models.Model):
    """
    Model representing a single sticky note.
    """
    # 1. Title Field:
    # A short, required field for the note's heading.
    title = models.CharField(
        max_length=250,
        verbose_name="Title"
    )
    
    # 2. Content Field:
    # A larger text field to hold the body of the note.
    content = models.TextField(
        verbose_name="Content",
        help_text="The main content of the sticky note."
    )
    
    # 3. Create Timestamp:
    # A timestamp for when the note was created.
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At"
    )
    
    # 4. Update Timestamp:
    # A timestamp for when the note was last modified.
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Last Updated"
    )

    # Class to organise the notes.
    class Meta:
        # Orders notes by creation date, newest first
        ordering = ['-created_at'] 
        verbose_name = "Sticky Note"
        verbose_name_plural = "Sticky Notes"

    def __str__(self):
        """String representation of the Note object."""
        # This is what appears in the Django Admin and shell
        return self.title
    
    def get_absolute_url(self):
        # Used by CreateView and UpdateView to know where to redirect
        return reverse('note_detail', args=[str(self.id)])