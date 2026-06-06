from django.urls import path

from guest_book.views import home_page, create_entry

urlpatterns = [
    path('', home_page, name='home'),
    path('create/', create_entry, name='create'),
]