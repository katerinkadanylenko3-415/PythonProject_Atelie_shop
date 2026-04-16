import uuid

from django.db import models
from django.conf import settings
from django.template.defaultfilters import slugify
from django.urls import reverse


STATUS_CHOICES = [
    ('new', 'Нове'),
    ('in_progress', 'В роботі'),
    ('completed', 'Завершено'),
    ('canceled', 'Скасовано'),
]


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва категорії")
    slug = models.SlugField(unique=True)
    image = models.ImageField(upload_to='categories/', null=True, blank=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category_detail', kwargs={'slug': self.slug})


class Service(models.Model):
    category = models.ForeignKey(Category, related_name='services', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.category.name})"

class Order(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL, # Обов'язково додаємо це!
        null=True,
        blank=True,
        verbose_name="Користувач")



    customer_name = models.CharField(max_length=100, verbose_name="Ім'я клієнта")
    customer_phone = models.CharField(max_length=20, verbose_name="Телефон")
    service = models.ForeignKey('Service', on_delete=models.CASCADE, verbose_name="Послуга")
    message = models.TextField(blank=True, verbose_name="Коментар до замовлення")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата замовлення")
    image = models.ImageField(upload_to='orders/', null=True, blank=True, verbose_name="Фото пошкодження")


    def __str__(self):
        return f"Замовлення №{self.id} - {self.customer_name}"

    class Meta:
        verbose_name = "Замовлення"
        verbose_name_plural = "Замовлення"



class GalleryItem(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва роботи")
    image_before = models.ImageField(upload_to='gallery/', verbose_name="Фото ДО")
    image_after = models.ImageField(upload_to='gallery/', verbose_name="Фото ПІСЛЯ")
    description = models.TextField(blank=True, verbose_name="Опис виконаної роботи")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Робота в галереї"
        verbose_name_plural = "Галерея До і Після"

    def __str__(self):
        return self.title




from django.db import models
from django.contrib.auth.models import User

from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class DesignerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='designer_profile')
    channel_name = models.CharField(max_length=255, verbose_name="Назва каналу")
    full_name = models.CharField(max_length=255, verbose_name="Ім'я дизайнера")
    phone = models.CharField(max_length=20, verbose_name="Номер телефону")
    email = models.EmailField(verbose_name="Емейл")

    brand_name = models.CharField(max_length=100, default="Майстер", verbose_name="Назва бренду")
    slug = models.SlugField(unique=True, blank=True, null=True, verbose_name="Слаг для посилання")

    specialization = models.CharField(max_length=255, blank=True, verbose_name="Спеціалізація")
    about = models.TextField(blank=True, null=True, verbose_name="Про себе")

    followers = models.ManyToManyField(User, related_name='following', blank=True)

    @property
    def followers_count(self):
        return self.followers.count()

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.brand_name)
            self.slug = base_slug
            # Перевірка: якщо такий слаг вже зайнятий, додаємо унікальний хвіст
            while DesignerProfile.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{uuid.uuid4().hex[:4]}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.brand_name} (@{self.user.username})"





class Post(models.Model):
    designer = models.ForeignKey(DesignerProfile, on_delete=models.CASCADE, related_name='posts')
    image = models.ImageField(upload_to='designer_posts/', verbose_name="Фото")
    description = models.TextField(verbose_name="Опис")
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_posts', blank=True)

    @property
    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return f"Пост від {self.designer.brand_name} - {self.created_at.strftime('%d.%m.%Y')}"




class Discount(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва акції")
    description = models.TextField(verbose_name="Опис знижки")
    percentage = models.IntegerField(verbose_name="Відсоток знижки", help_text="Наприклад: 20")
    image = models.ImageField(upload_to='discounts/', verbose_name="Банер знижки")
    is_active = models.BooleanField(default=True, verbose_name="Активна")
    end_date = models.DateField(null=True, blank=True, verbose_name="Дата завершення")
    promo_code = models.CharField(max_length=50, default="MAISON2026")

    def __str__(self):
        return f"{self.title} - {self.percentage}%"

    class Meta:
        verbose_name = "Знижка"
        verbose_name_plural = "Знижки"



from django.db import models
from django.contrib.auth.models import User

class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_subscriptions')
    designer = models.ForeignKey('DesignerProfile', on_delete=models.CASCADE, related_name='designer_followers_set')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'designer') # Захист від подвійних підписок

    def __str__(self):
        return f"{self.user.username} підписався на {self.designer.nickname}"