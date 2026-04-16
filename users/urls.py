from django.urls import path
from . import views

urlpatterns = [
    path('cabinet/', views.cabinet_redirect, name='cabinet'),
    path('dashboard/', views.customer_dashboard, name='dashboard'),
    path('designer-panel/', views.designer_dashboard, name='designer_dashboard'),
    path('switch-role/', views.switch_role, name='switch_role'),
]
