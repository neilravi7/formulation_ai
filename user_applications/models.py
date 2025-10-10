from django.db import models
from applications.models import Application
from django.conf import settings
# Create your models here.

class UserApplication(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    application = models.ForeignKey(Application, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'application')
        db_table = 'user_applications'

    def __str__(self) -> str:
        return f"{self.user} -> {self.application}"