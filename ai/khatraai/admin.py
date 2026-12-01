from django.contrib import admin
from .models import Prompt, Category, Tool

# Register your models here.
admin.site.register(Prompt)
admin.site.register(Category)
admin.site.register(Tool)