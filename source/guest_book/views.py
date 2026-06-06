from django.shortcuts import render, redirect

from .forms import GuestBookForm
from .models import GuestBook

def home_page(request):
    guest_books = GuestBook.objects.filter(status='active').order_by('-created_at')
    context = {'guest_books': guest_books}
    return render(request, 'guest_book/index.html', context)
def create_entry(request):
    if request.method == 'POST':
        form = GuestBookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = GuestBookForm()
    return render(request, 'guest_book/create.html', {'form': form})