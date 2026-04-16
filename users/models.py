from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    ROLE_CHOICES = [
        ('customer', 'Замовник'),
        ('designer', 'Дизайнер'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='customer')
    bio = models.TextField(max_length=500, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    # liked_posts = models.ManyToManyField('blog.Post', blank=True, related_name='liked_by')

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"



