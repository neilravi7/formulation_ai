from django.shortcuts import redirect
from applications.models import Application

class AppAccessMixin:
    app_slug_field = 'slug'

    def dispatch(self, request, *args, **kwargs):
        slug = kwargs.get(self.app_slug_field)

        # Use self.request for CBVs
        if not self.request.user.is_authenticated:
            return redirect('accounts:login')

        app = Application.objects.filter(slug=slug).first()
        if not app:
            return redirect('accounts:dashboard')

        # Check user access via UserApplication model
        has_access = self.request.user.userapplication_set.filter(application=app).exists()
        if not has_access:
            return redirect('accounts:dashboard')

        # Continue normal processing
        return super().dispatch(request, *args, **kwargs)
