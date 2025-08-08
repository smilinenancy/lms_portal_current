from django.urls import path
from . import views
from django.urls import path
from .views import *

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('readers/', views.readers_tab, name='readers_tab'),
    path('readers/add', views.save_reader, name='save_reader'),
    path('books/', books_tab, name='books'),
    path('books/add', add_book, name='add_book'),
    path('books/upload', upload_books, name='upload_books'),
    path('books/add_to_bag/<int:book_id>/', add_to_bag, name='add_to_bag')
]
