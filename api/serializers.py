from rest_framework import serializers
from .models import Book, Author, Genre, Employee, Store, Order, OrderItem, Cart, CartItem

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'bio']

class BookSerializer(serializers.ModelSerializer):
    authors = AuthorSerializer(many=True)
    genre = GenreSerializer(many=True)
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = ['id', 'title', 'authors', 'genre', 'price', 'is_available', 'image_url']
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        # Форматируем цену
        data['price'] = f"{float(data['price']):.2f} ₽"
        # Убираем null поля
        if data['genre'] is None:
            data.pop('genre')
        return data
    
    def get_image_url(self, obj):
        if obj.image:
            return self.context['request'].build_absolute_uri(obj.image.url)
        return None

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id', 'full_name', 'phone']

class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['id', 'address', 'phone']

class OrderItemSerializer(serializers.ModelSerializer):
    book = BookSerializer()
    
    class Meta:
        model = OrderItem
        fields = ['book', 'quantity', 'price']

class OrderSerializer(serializers.ModelSerializer):
    books = OrderItemSerializer(source='order_items', many=True)
    store = StoreSerializer()
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'books', 'store', 'client_name', 'client_phone', 'created_at', 'total_price']

    def get_total_price(self, obj):
        return obj.total_price()
    
class CartItemSerializer(serializers.ModelSerializer):
    book = BookSerializer()
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['id', 'book', 'quantity', 'total_price']

    def get_total_price(self, obj):
        return obj.total_price

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, source='cart_items')  # Используем source
    total = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'items', 'total']

    def get_total(self, obj):
        return sum(item.price for item in obj.cart_items.all())