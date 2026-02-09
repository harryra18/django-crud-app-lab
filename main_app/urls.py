from django.urls import path
from .views import (
    BookList, BookDetail, BookCreate, BookUpdate, BookDelete
)

urlpatterns = [
    path('books/', BookList.as_view(), name='books_index'),
    path('books/<int:pk>/', BookDetail.as_view(), name='books_detail'),
    path('books/create/', BookCreate.as_view(), name='books_create'),
    path('books/<int:pk>/update/', BookUpdate.as_view(), name='books_update'),
    path('books/<int:pk>/delete/', BookDelete.as_view(), name='books_delete'),
]