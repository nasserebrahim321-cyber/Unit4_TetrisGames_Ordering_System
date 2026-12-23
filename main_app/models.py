from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django_ckeditor_5.fields import CKEditor5Field

# Create your models here.

class User(AbstractUser):
    full_name= models.CharField(max_length=40, blank=False)
    email_address= models.EmailField(max_length=150, null=False)
    phone= models.CharField(max_length=15, blank=True, default='00000000')
    main_address = models.CharField(max_length=100, blank=True)

class Category(models.Model):
    name= models.CharField(max_length=15,blank=False)
    category_from= models.ForeignKey('Category',on_delete=models.SET_NULL, null=True,related_name="subcategory_of")

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table = 'category'

class UserAddress(models.Model):
    shipping_address= models.CharField(max_length=100, blank=False) 
    user= models.ForeignKey(User,on_delete=models.CASCADE,related_name='customer_address')

    def __str__(self):
        return f'{self.shipping_address}'

    class Meta:
        db_table = 'user_address'


class Product(models.Model):
    name= models.CharField(max_length=100, blank=False)
    price= models.DecimalField(max_digits=10, decimal_places=3, null=False)
    description= CKEditor5Field('Description', config_name='default', blank=True)
    image= models.CharField(blank=True)
    available_quantity= models.IntegerField()
    category= models.ForeignKey(Category,on_delete=models.SET_NULL,null=True,related_name='product_category')

    def __str__(self):
        return f'{self.name} : \n {self.description}'

    class Meta:
        db_table = 'product'

class Order(models.Model):
    order_date= models.DateTimeField(default=timezone.now)
    total_amount= models.DecimalField(default=0.00)
    #customer_address= models.ForeignKey(UserAddress,on_delete=models.SET_NULL,null=True,related_name='customer_delivery_address')
    customer_address= models.CharField(max_length=250, blank=True)
    products = models.ManyToManyField(Product,through='order_product',related_name='orders')

    def __str__(self):
        return f'the order made on: {self.order_date} with total of {self.total_amount}'

    class Meta:
        db_table = 'orders'

class Order_Product(models.Model):
    ordered_products_quantity = models.IntegerField()
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='order_with_items')
    product = models.ForeignKey(Product,on_delete=models.SET_NULL, null=True ,related_name='product_belong_to_that_product')

    def __str__(self):
        return f'quantity : {self.ordered_item_quantity}'

    class Meta:
        db_table = 'order_product'


class Payment(models.Model):
    order = models.OneToOneField(Order,on_delete=models.CASCADE, primary_key=True)
    method = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=3, null=False)

    def __str__(self):
        return f'method : {self.method} amount : {self.amount} '

    class Meta:
        db_table = 'payment'
    
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s Cart"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE,related_name='cart')
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='product')
    quantity = models.IntegerField(default=0)
    

    def __str__(self):
        return self.product.name
    

        
