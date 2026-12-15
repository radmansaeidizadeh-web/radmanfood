from django.db import transaction
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .models import Category, Product, Order, OrderItem, CustomerAddress
from .serializers import CategorySerializer, ProductSerializer, OrderSerializer

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.filter(is_active=True).order_by('sort_order')
    serializer_class = CategorySerializer

class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProductSerializer
    def get_queryset(self):
        qs = Product.objects.filter(is_available=True).select_related('category')
        cat = self.request.query_params.get('category')
        q = self.request.query_params.get('q')
        if cat: qs = qs.filter(category__slug=cat)
        if q: qs = qs.filter(title__icontains=q)
        return qs.order_by('-is_featured', 'title')

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order(request):
    lines = request.data.get('items', [])
    address_id = request.data.get('address_id')
    method = request.data.get('payment_method')
    if method not in ('card_transfer', 'cash') or not lines:
        return Response({'detail': 'اطلاعات سفارش ناقص است.'}, status=400)
    try:
        address = CustomerAddress.objects.get(pk=address_id, user=request.user)
    except CustomerAddress.DoesNotExist:
        return Response({'detail': 'آدرس معتبر نیست.'}, status=400)
    with transaction.atomic():
        order = Order.objects.create(user=request.user, address=address, total=0, payment_method=method)
        total = 0
        for line in lines:
            try:
                product = Product.objects.select_for_update().get(pk=line['product_id'], is_available=True)
                qty = max(1, min(int(line['quantity']), 30))
            except (Product.DoesNotExist, KeyError, ValueError, TypeError):
                transaction.set_rollback(True)
                return Response({'detail': 'یکی از محصولات معتبر یا موجود نیست.'}, status=400)
            OrderItem.objects.create(order=order, product=product, title_snapshot=product.title, unit_price=product.price, quantity=qty)
            total += product.price * qty
        order.total = total
        order.save(update_fields=['total'])
    return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_orders(request):
    qs = Order.objects.filter(user=request.user).prefetch_related('items').order_by('-created_at')
    return Response(OrderSerializer(qs, many=True).data)

@api_view(['GET'])
@permission_classes([AllowAny])
def health(request):
    return Response({'status': 'ok', 'service': 'radmanfood-api'})
