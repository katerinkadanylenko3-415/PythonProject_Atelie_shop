from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('gallery/', views.gallery_view, name='gallery'),
    path('order/cancel/<int:order_id>/', views.cancel_order, name='cancel_order'),
    path('about/', views.about_view, name='about'),
    path('contacts/', views.contacts_view, name='contacts'),
    path('instagram/', views.instagram_feed, name='instagram_feed'),
    path('discounts/', views.discount_list, name='discount_list'),
    path('designers/', views.designers_list, name='designers_list'),
    path('subscribe/<int:designer_id>/', views.toggle_subscribe, name='toggle_subscribe'),
    path('chat/', views.chat_bot_view, name='chat_bot'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('designer-panel/', views.designer_panel, name='designer_panel'),
    path('switch-to-designer/', views.switch_to_designer, name='switch_to_designer'),
    path('switch-to-client/', views.switch_to_client, name='switch_to_client'),
    path('switch-to-customer/', views.switch_to_customer, name='switch_to_customer'),
    path('set-client/', views.set_role_client, name='set_role_client'),
    path('reset-role/', views.reset_role, name='reset_role'),
    path('designer/<slug:slug>/', views.designer_detail, name='designer_detail'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
