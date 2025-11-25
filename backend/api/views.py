from rest_framework import generics
from .models import Book
from .serializers import BookSerializer

class BookListCreateView(generics.ListCreateAPIView): #(generics.ListCreateAPIView)で「一覧取得」と「新規作成」の両方の機能
    queryset = Book.objects.all()
    serializer_class = BookSerializer
