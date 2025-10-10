from django.shortcuts import render, get_object_or_404
from django.views import View
from .models import Application

class ApplicationDetailView(View):
    def get(self, request, slug):
        app = get_object_or_404(Application, slug=slug)
        return render(request, 'applications/detail.html', {'app': app})