from django.shortcuts import render, redirect
from .models import Reader
import csv
from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator
from django.contrib import messages
import csv
from django.conf import settings
from .models import Reader, Book, BookBag
from django.http import HttpResponse

# Home view
def home(request):
    return render(request, 'home.html', context={"current_tab": "home"})

# Readers GET + search view
def readers_tab(request):
    if request.method == "GET":
        readers = Reader.objects.all()
        return render(request, 'readers.html', context={
            "current_tab": "readers",
            "readers": readers
        })
    else:
        query = request.POST.get('query', '')
        readers = Reader.objects.filter(reader_name__icontains=query)
        return render(request, 'readers.html', context={
            "current_tab": "readers",
            "readers": readers,
            "query": query
        })

def save_reader(request):
    reader_item = Reader(reference_id=request.POST['reader_ref_id'],
                         reader_name=request.POST['reader_name'],
                         reader_contact=request.POST['reader_contact'],
                             reader_address=request.POST['address'],
                         active=True
                         )
    reader_item.save()
    return redirect('/readers')

from django.core.paginator import Paginator
from django.contrib import messages
import csv
from django.conf import settings

# BOOKS TAB VIEW
def books_tab(request):
    if request.method == "GET":
            books = Book.objects.all()
            return render(request, 'books.html', {
                'current_tab': 'books',
            })
    else:
        query = request.GET.get('query', '')
        books = Book.objects.all()

        if query:
            books = books.filter(title__icontains=query)

        return render(request, 'books.html', {
            'current_tab': 'books',
            'query': query
        })

# ADD BOOK MANUALLY
def add_book(request):
    if request.method == 'POST':
        title = request.POST['title']
        author = request.POST['author']
        publisher = request.POST['publisher']
        year = request.POST['year']
        isbn = request.POST['isbn']
        cover = request.FILES.get('cover')

        Book.objects.create(
            title=title,
            author=author,
            publisher=publisher,
            year=year,
            isbn=isbn,
            cover=cover
        )
        messages.success(request, 'Book added successfully!')
        return redirect('books')

    return render(request, 'add_book.html', {'current_tab': 'books'})

# UPLOAD CSV
def upload_books(request):
    if request.method == 'POST' and request.FILES['csv_file']:
        csv_file = request.FILES['csv_file']
        decoded_file = csv_file.read().decode('utf-8').splitlines()
        reader = csv.DictReader(decoded_file)

        for row in reader:
            Book.objects.create(
                title=row['title'],
                author=row['author'],
                publisher=row['publisher'],
                year=int(row['year']),
                isbn=row['isbn']
            )

        messages.success(request, 'Books uploaded successfully!')
        return redirect('books')

    return render(request,' upload_books.html', {'current_tab': 'books'})

# ADD TO BAG
def add_to_bag(request, book_id):
    if request.method == 'POST':
        reader_id = request.POST['reader_id']
        reader_obj = Reader.objects.get(id=reader_id)
        book_obj = Book.objects.get(id=book_id)

        BookBag.objects.create(reader=reader_obj, book=book_obj)
        messages.success(request, 'Book added to reader\'s bag.')
        return redirect('books')

    return HttpResponse('Invalid request', status=400)
