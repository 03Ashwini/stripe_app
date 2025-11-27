from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('', views.home, name='home'),
    path('create-checkout/', views.create_checkout, name='create_checkout'),
    path('success/<int:order_id>/', views.payment_success, name='payment_success'),
]
