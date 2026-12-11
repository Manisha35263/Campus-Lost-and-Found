
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('add/', views.add_item, name='add_item'),
    path('my-reports/', views.my_reports, name='my_reports'),
    path('edit/<int:id>/', views.edit_item, name='edit_item'),
    path('delete/<int:id>/', views.delete_item, name='delete_item'),
    path('returned/<int:id>/', views.mark_returned, name='mark_returned'),
    path('item/<int:id>/', views.item_detail, name='item_detail'),
]
