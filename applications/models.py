from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Application(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=255, blank=True, null=True)
    description = models.TextField()
    entry_url_name = models.CharField(
        max_length=255,
        help_text="Django URL name to redirect users to this app’s main page, e.g., 'formula-reader/overview'",
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'application'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # Check if application name slug is changed otherwise leave it as is.
        # Auto Generated slug.
        new_slug = slugify(self.name)
        if not self.slug or self.slug != new_slug:
            self.slug = new_slug

        # Auto generated entry_url_name only once.
        if not self.entry_url_name:
            self.entry_url_name = f'{self.slug.replace("-", "_")}:overview'
        
        # Always call parent save to persist all fields
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        """Return the URL to this application's detail view."""
        return reverse('applications:details', kwargs={'slug': self.slug})