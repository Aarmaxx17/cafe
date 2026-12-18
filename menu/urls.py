from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_list, name='menu_list'),
    path('delete/<int:pk>/', views.delete_item, name='delete_item'),
]
