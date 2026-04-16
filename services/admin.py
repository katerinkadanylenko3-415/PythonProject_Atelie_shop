from django.contrib import admin
from .models import Category, Service

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)


from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'customer_phone', 'service', 'status', 'created_at')
    list_filter = ('status', 'service__category')
    search_fields = ('customer_name', 'customer_phone')


from .models import GalleryItem

@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')



from .models import Discount

@admin.register(Discount)
class DiscountAdmin(admin.ModelAdmin):
    list_display = ('title', 'percentage', 'is_active', 'end_date')
    list_filter = ('is_active',)



from django.contrib import admin
from .models import DesignerProfile  # Імпортуємо твою модель

@admin.register(DesignerProfile)
class DesignerProfileAdmin(admin.ModelAdmin):
    # Відображаємо корисні колонки у списку
    list_display = ('user', 'brand_name', 'slug')
    # Дозволяємо редагувати бренд та слаг
    fields = ('user', 'brand_name', 'slug', 'specialization')
    # Автоматично заповнювати слаг, коли пишеш назву бренду
    prepopulated_fields = {'slug': ('brand_name',)}