from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Application
from user_applications.models import UserApplication
from django.contrib.auth.mixins import LoginRequiredMixin

class ApplicationDetailView(LoginRequiredMixin, View):

    def get(self, request, slug):
        app = get_object_or_404(Application, slug=slug)
        return redirect(app.entry_url_name, slug=app.slug)