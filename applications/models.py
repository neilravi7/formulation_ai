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

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        if not self.entry_url_name:
            self.entry_url_name = f'{self.slug.replace("-", "_")}:overview'
            super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('applications:details', kwargs={'slug': self.slug})