from rest_framework import viewsets, status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Book, Author, Genre, Employee, Store, Order, OrderItem, Cart, CartItem
from .serializers import (
    BookSerializer, 
    AuthorSerializer, 
    GenreSerializer,
    EmployeeSerializer,
    StoreSerializer,
    OrderSerializer,
    OrderItemSerializer,
    CartItemSerializer,
    CartSerializer
)

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['authors', 'genre', 'is_available']

    def get_serializer_context(self):
        return {'request': self.request}

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def perform_create(self, serializer):
        order = serializer.save()
        books_data = self.request.data.get('books', [])
        
        for book_data in books_data:
            book = get_object_or_404(Book, pk=book_data['id'])
            OrderItem.objects.create(
                order=order,
                book=book,
                quantity=book_data.get('quantity', 1),
                price=book.price
            )

class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer
    queryset = Cart.objects.all()

    @action(detail=False, methods=['post'])
    def add_item(self, request):
        try:
            # Получаем или создаем корзину
            cart, created = Cart.objects.get_or_create(id=1)
            
            book_id = request.data.get('book_id')
            quantity = int(request.data.get('quantity', 1))
            
            if quantity < 1:
                return Response(
                    {'error': 'Quantity must be at least 1'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            book = get_object_or_404(Book, pk=book_id)
            
            # Удаляем существующий элемент, если есть, чтобы избежать дублирования
            CartItem.objects.filter(cart=cart, book=book).delete()
            
            # Создаем новый элемент корзины
            cart_item = CartItem.objects.create(
                cart=cart,
                book=book,
                quantity=quantity
            )
            
            serializer = CartItemSerializer(cart_item)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class CartItemViewSet(viewsets.ModelViewSet):
    serializer_class = CartItemSerializer

    def get_queryset(self):
        return CartItem.objects.filter(cart_id=1)  # Фильтр по простой корзине

    def perform_create(self, serializer):
        cart, _ = Cart.objects.get_or_create(id=1)
        serializer.save(cart=cart)