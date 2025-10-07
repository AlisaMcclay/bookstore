from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID автора')
    name = models.CharField(max_length=100, verbose_name='ФИО автора')
    bio = models.TextField(blank=True, null=True, verbose_name='Биография')

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'

    def __str__(self):
        return self.name

class Genre(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID жанра')
    name = models.CharField(max_length=50, unique=True, verbose_name='Название жанра')

    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'

    def __str__(self):
        return self.name

class Book(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID книги')
    title = models.CharField(max_length=200, verbose_name='Название книги')
    authors = models.ManyToManyField(Author, verbose_name='Авторы')
    genre = models.ManyToManyField(Genre, blank=True, verbose_name='Жанры')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Стоимость (руб)')
    is_available = models.BooleanField(default=True, verbose_name='Доступен')
    image = models.ImageField(
        upload_to='book_covers/',
        null=True,
        blank=True,
        verbose_name='Обложка книги'
    )

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'

    def __str__(self):
        return f"{self.title} (ID: {self.id})"

class Employee(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID сотрудника')
    full_name = models.CharField(max_length=100, verbose_name='ФИО сотрудника')
    phone = models.CharField(max_length=20, verbose_name='Телефон')

    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return f"{self.full_name} (ID: {self.id})"

class Store(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID магазина')
    address = models.CharField(max_length=200, verbose_name='Адрес магазина')
    phone = models.CharField(max_length=20, verbose_name='Телефон магазина')

    class Meta:
        verbose_name = 'Магазин'
        verbose_name_plural = 'Магазины'

    def __str__(self):
        return f"Магазин #{self.id} ({self.address})"

class Order(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID заказа')
    books = models.ManyToManyField(Book, through='OrderItem', verbose_name='Книги')
    store = models.ForeignKey(Store, on_delete=models.CASCADE, verbose_name='Магазин')
    client_name = models.CharField(max_length=100, verbose_name='ФИО клиента')
    client_phone = models.CharField(max_length=20, verbose_name='Телефон клиента')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f"Заказ #{self.id}"
    
    def total_price(self):
        return sum(item.price for item in self.order_items.all())
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Цена на момент заказа

def __str__(self):
    return f"{self.book.title} (x{self.quantity}) в заказе #{self.order.id}"

class Cart(models.Model):
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    # Добавляем related_name для связи с CartItem
    @property
    def items(self):
        return self.cartitem_set.all()

    def total_price(self):
        return sum(item.price for item in self.items.all())

class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart, 
        on_delete=models.CASCADE,
        related_name='cart_items'  # Явно указываем имя связи
    )
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    @property
    def price(self):
        return self.book.price * self.quantity