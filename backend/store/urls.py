from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ProductViewSet, create_order, my_orders, health

router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='category')
router.register('products', ProductViewSet, basename='product')
urlpatterns = [
    path('', include(router.urls)),
    path('orders/', create_order),
    path('orders/mine/', my_orders),
    path('health/', health),
]
