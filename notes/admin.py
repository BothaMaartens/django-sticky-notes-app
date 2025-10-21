from django.contrib import admin

# Register your models here.
from .models import Note # Import your Note model

# Register your model
admin.site.register(Note)