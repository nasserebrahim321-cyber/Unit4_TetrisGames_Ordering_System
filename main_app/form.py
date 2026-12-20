from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Category, UserAddress, Order, Product, Payment, Order_Product


class TetrisUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','full_name', 'email_address', 'phone', 'main_address']


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'category_from']

    category_from = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False)


class UserAddressForm(forms.ModelForm):
    class Meta:
        model = UserAddress
        fields = ['shipping_address', 'user']


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['order_date', 'total_amount', 'customer_address']


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','price','description','image','available_quantity','category']


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['order', 'method', 'amount']


class OrderProductForm(forms.ModelForm):
    class Meta:
        model = Order_Product
        fields = ['ordered_products_quantity', 'order', 'product']

