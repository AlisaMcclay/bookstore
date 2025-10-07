from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BookViewSet, 
    AuthorViewSet, 
    GenreViewSet,
    EmployeeViewSet,
    StoreViewSet,
    OrderViewSet,
    OrderViewSet,
    CartViewSet,
    CartItemViewSet
)

router = DefaultRouter()
router.register(r'books', BookViewSet)
router.register(r'authors', AuthorViewSet)
router.register(r'genres', GenreViewSet)
router.register(r'employees', EmployeeViewSet)
router.register(r'stores', StoreViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'cart/items', CartItemViewSet, basename='cartitem')

urlpatterns = [
    path('', include(router.urls)),
    path('api/', include(router.urls)),
]