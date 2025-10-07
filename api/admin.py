from django.contrib import admin
from .models import Book, Author, Genre, Employee, Store, Order, OrderItem

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'bio_short')
    exclude = ('bio',)
    
    def bio_short(self, obj):
        return f"{obj.bio[:50]}..." if obj.bio else "-"
    bio_short.short_description = 'Биография'

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'display_authors', 'display_genres', 'price', 'is_available')
    search_fields = ('title', 'authors__name', 'genre__name')
    filter_horizontal = ('authors', 'genre')
    list_filter = ('genre', 'is_available')

    def display_authors(self, obj):
        return ", ".join([author.name for author in obj.authors.all()])
    display_authors.short_description = 'Авторы'

    def display_genres(self, obj):
        return ", ".join([genre.name for genre in obj.genre.all()]) if obj.genre.exists() else "-"
    display_genres.short_description = 'Жанры'

    def price_display(self, obj):
        return f"{obj.price} ₽"
    price_display.short_description = 'Цена'

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone')
    search_fields = ('full_name', 'phone')

@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('id', 'address', 'phone')
    search_fields = ('address', 'phone')

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1  # Количество пустых форм для добавления новых книг

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'client_name', 'store_info', 'created_at', 'total_price')
    list_filter = ('store', 'created_at')
    search_fields = ('client_name', 'client_phone')
    inlines = [OrderItemInline]
    
    def store_info(self, obj):
        return f"Магазин #{obj.store.id}"
    store_info.short_description = 'Магазин'
    
    def total_price(self, obj):
        return f"{obj.total_price()} ₽"
    total_price.short_description = 'Сумма заказа'