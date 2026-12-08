from django.urls import path
from . import views

urlpatterns = [
    path('', views.service_list, name='service_list'),
    path('signup/', views.signup, name='signup'),
    path('book/<int:service_id>/', views.create_booking, name='create_booking'),
]