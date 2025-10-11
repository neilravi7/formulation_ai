from django.contrib import admin

# Register your models here.
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'description', 'created_at', 'updated_at')