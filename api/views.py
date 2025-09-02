from django.shortcuts import render
from rest_framework import generics
from book_management.models import Book
from .serailizers import BookSerializer
# Create your views here.

class BooksView(generics.CreateAPIView, generics.ListAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    # print("======Ram=====")

class BookDetailsView(generics.RetrieveAPIView, generics.UpdateAPIView, generics.DestroyAPIView):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    lookup_field='pk'