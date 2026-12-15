from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    title = models.CharField(max_length=80)
    slug = models.SlugField(unique=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.title

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')
    title = models.CharField(max_length=140)
    description = models.TextField(blank=True)
    price = models.PositiveIntegerField(help_text='Price in toman')
    image_url = models.URLField(blank=True)
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title

class CustomerAddress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    title = models.CharField(max_length=60, default='خانه')
    full_address = models.TextField()
    phone = models.CharField(max_length=20)
    def __str__(self): return f'{self.user.username} - {self.title}'

class Order(models.Model):
    STATUS = [('pending','در انتظار تأیید'),('confirmed','تأیید شده'),('preparing','در حال آماده‌سازی'),('sent','ارسال شده'),('delivered','تحویل شده'),('cancelled','لغو شده')]
    PAYMENT = [('card_transfer','کارت به کارت'),('cash','پرداخت در محل')]
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='orders')
    address = models.ForeignKey(CustomerAddress, on_delete=models.PROTECT)
    total = models.PositiveIntegerField()
    payment_method = models.CharField(max_length=20, choices=PAYMENT)
    status = models.CharField(max_length=20, choices=STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'#{self.pk} - {self.user.username}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    title_snapshot = models.CharField(max_length=140)
    unit_price = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField()

class PaymentProof(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='payment_proof')
    reference_code = models.CharField(max_length=100, blank=True)
    receipt = models.ImageField(upload_to='receipts/', blank=True)
    is_verified = models.BooleanField(default=False)
    admin_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
