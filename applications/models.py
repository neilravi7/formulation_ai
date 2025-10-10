from django.db import models
from django.utils.text import slugify
from django.urls import reverse

# Create your models here.
class Application(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=255, null=True, blank=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add= True)
    updated_at = models.DateTimeField(auto_now= True)

    class Meta:
        db_table = 'application'

    def __str__(self):
        return self.name
    
    def get_absolute_url(self, *args, **kwargs):
        return reverse('applications:details', kwargs={"slug":self.slug})
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super(Application, self).save(*args, **kwargs)