from django.urls import path

from guest_book.views import home_page

urlpatterns = [
    path('', home_page, name='home'),
]