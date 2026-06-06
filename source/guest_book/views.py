from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .forms import GuestBookForm, SearchForm
from .models import GuestBook

def home_page(request):
    search_form = SearchForm(request.GET)
    guest_books = GuestBook.objects.filter(status='active').order_by('-created_at')
    author_name = request.GET.get('author_name')
    if author_name:
        guest_books = guest_books.filter(author_name=author_name)
    if request.method == 'POST':
        form = GuestBookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = GuestBookForm()
    context = {'guest_books': guest_books, 'search_form': search_form, 'form': form}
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

def update_entry(request, pk):
    guest_book = get_object_or_404(GuestBook, pk=pk)
    if request.method == 'POST':
        form = GuestBookForm(request.POST, instance=guest_book)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = GuestBookForm(instance=guest_book)
    return render(request, 'guest_book/create.html', {'form': form})

def delete_entry(request, pk):
    guest_book = get_object_or_404(GuestBook, pk=pk)
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if not email:
            messages.error(request, 'Email обязателен для заполнения!')
            return render(request, 'guest_book/delete.html', {'guest_book': guest_book})
        if email != guest_book.author_email:
            messages.error(request, 'Email введён неверно!')
            return render(request, 'guest_book/delete.html', {'guest_book': guest_book})
        guest_book.delete()
        return redirect('home')
    return render(request, 'guest_book/delete.html', {'guest_book': guest_book})
