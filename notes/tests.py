# ********* M06T04 – Django – Sticky Notes Application Part 2 *********

# ************************** Practical Task ***************************

# ************************** notes/tests.py ***************************

# This file contains all imports and coding to test the Sticky Notes
# application.

from django.test import TestCase, Client
from django.urls import reverse
from .models import Note
from .forms import NoteForm

# --- Test Data ---

TEST_TITLE = "Test Sticky Note"
TEST_CONTENT = "This is the content for the sticky note used during testing."
UPDATE_TITLE = "Updated Test Title"

# Model testing class

class NoteModelTests(TestCase):
    """
    Tests the Note model's structure, string representation, and 
    absolute URL.
    """

    @classmethod
    def setUpTestData(cls):
        """Set up non-modified objects used by all test methods."""
        cls.note = Note.objects.create(
            title=TEST_TITLE,
            content=TEST_CONTENT
        )

    def test_title_label(self):
        """Verify the verbose name for the title field is correct."""
        field_label = self.note._meta.get_field('title').verbose_name
        self.assertEqual(field_label, 'Title')

    def test_title_max_length(self):
        """Verify the maximum length constraint for the title field 
        (250 in models.py)."""
        max_length = self.note._meta.get_field('title').max_length
        self.assertEqual(max_length, 250)

    def test_get_absolute_url(self):
        """Verify that get_absolute_url returns the correct detail 
        URL."""
        # Assumes the URL name 'note_detail' is correctly defined in 
        # notes/urls.py
        expected_url = reverse('note_detail', args=[str(self.note.id)])
        self.assertEqual(self.note.get_absolute_url(), expected_url)

    def test_string_representation(self):
        """Verify the __str__ method returns the note title."""
        self.assertEqual(str(self.note), TEST_TITLE)

# View/URL testing class

class NoteViewTests(TestCase):
    """
    Tests the functionality and status codes of all application views/URLs.
    """

    def setUp(self):
        """Set up a test client and a sample note for repeated use."""
        self.client = Client()
        self.note = Note.objects.create(title=TEST_TITLE, content=TEST_CONTENT)

    # Read the list test

    def test_note_list_view_status_code(self):
        """Test the list view (home page) loads successfully."""
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)

    # Read the detail test

    def test_note_detail_view_status_code(self):
        """Test the detail view for a specific note loads successfully."""
        response = self.client.get(reverse('note_detail', args=[self.note.id]))
        self.assertEqual(response.status_code, 200)

    def test_note_detail_view_uses_correct_template(self):
        """Test the detail view uses the expected template file."""
        response = self.client.get(reverse('note_detail', args=[self.note.id]))
        self.assertTemplateUsed(response, 'notes/note_detail.html')

    # Create note tests

    def test_note_create_view_status_code(self):
        """Test the create form page loads successfully."""
        response = self.client.get(reverse('note_form'))
        self.assertEqual(response.status_code, 200)

    def test_note_create_new_note(self):
        """Test POST request successfully creates a new Note object."""
        new_note_data = {
            'title': 'New Note From Test',
            'content': 'Content of the new test note.',
        }
        # Initial count should be 1 (from setUp)
        initial_note_count = Note.objects.count()
        
        # POST the data
        response = self.client.post(reverse('note_form'),
                                    data=new_note_data, follow=True)

        # Check: 1. Object was created 2. Redirect was successful
        self.assertEqual(Note.objects.count(), initial_note_count + 1)
        # Note: Follow=True asserts a successful 200 after redirect
        self.assertEqual(response.status_code, 200)

    # Note Update test

    def test_note_update_view_status_code(self):
        """Test the update form page loads successfully."""
        response = self.client.get(reverse('note_form', args=[self.note.id]))
        self.assertEqual(response.status_code, 200)

    def test_note_update_note_content(self):
        """Test POST request successfully updates an existing Note object."""
        update_data = {
            'title': UPDATE_TITLE,
            'content': 'This content is brand new and updated.',
        }
        
        # POST the update data
        self.client.post(reverse('note_form', args=[self.note.id]),
                         data=update_data, follow=True)
        
        # Reload the object from the database to check changes
        self.note.refresh_from_db()
        
        # Verify the title was updated
        self.assertEqual(self.note.title, UPDATE_TITLE)
        
    # Note Delete tests

    def test_note_delete_view_status_code(self):
        """Test the delete confirmation page loads successfully."""
        # Assuming you have implemented the NoteDeleteView
        response = self.client.get(reverse('note_delete', args=[self.note.id]))
        self.assertEqual(response.status_code, 200)

    def test_note_delete_note_object(self):
        """Test POST request successfully deletes the Note object."""
        initial_count = Note.objects.count()

        # POST to the delete view
        response = self.client.post(reverse('note_delete', 
                                            args=[self.note.id]), follow=True)

        # Check: 1. Object was deleted 2. Redirect was successful
        self.assertEqual(Note.objects.count(), initial_count - 1)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'notes/note_list.html')


# Form testing class

class NoteFormTests(TestCase):
    """
    Tests the validation and structure of the NoteForm.
    """

    def test_note_form_valid_data(self):
        """Test the form is valid when all required data is provided."""
        form = NoteForm(data={'title': 'Valid Form', 'content':
                              'This form data is correct.'})
        self.assertTrue(form.is_valid())

    def test_note_form_missing_title(self):
        """Test the form is invalid when the required title is missing."""
        form = NoteForm(data={'title': '', 'content':
                              'Content is here, but no title.'})
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
