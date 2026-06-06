from django.urls import path

from guest_book.views import home_page, create_entry, update_entry, delete_entry

urlpatterns = [
    path('', home_page, name='home'),
    path('create/', create_entry, name='create'),
    path('update/<int:pk>/', update_entry, name='update'),
    path('delete/<int:pk>/', delete_entry, name='delete'),
]