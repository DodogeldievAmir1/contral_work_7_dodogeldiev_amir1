from django.shortcuts import render

from .models import GuestBook

def home_page(request):
    guest_books = GuestBook.objects.filter(status='active').order_by('-created_at')
    context = {'guest_books': guest_books}
    return render(request, 'guest_book/index.html', context)
