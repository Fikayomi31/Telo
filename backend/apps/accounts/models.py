from django.db import models
from django.contrib.auth.models import AbstractUser

from django.conf import settings

class User(AbstractUser):

    class Role(models.TextChoices):
        TAILOR = "TAILOR", "Tailor"
        ADMIN = "ADMIN", "Administator"

    role = models.CharField(max_length=20, choices=Role, default=Role.TAILOR)
    email = models.EmailField(unique=True)
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} - {self.role}"


class EmailVerificationToken(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="email_verification")
    email = models.EmailField(blank=True, default="")
    token = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    attempts = models.PositiveSmallIntegerField(default=0)
    is_used = models.BooleanField(default=False)
    expired_at = models.DateTimeField()

    def __str__(self):
        return f"Email verification - {self.user.email}"

