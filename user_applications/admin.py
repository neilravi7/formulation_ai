from django.contrib import admin

# Register your models here.
from .models import UserApplication

@admin.register(UserApplication)
class UserApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'application', 'registered_at')
    search_fields = ('user__username', 'application__name')