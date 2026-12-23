from django.http.response import HttpResponse
from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.db import transaction
from decimal import Decimal
from .models import *
from .form import *


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        #form = UserCreationForm(request.POST)
        form = TetrisUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            customer_group = Group.objects.get(name='CUSTOMER')
            user.groups.add(customer_group)
            login(request, user)
            return redirect('/dashboard')
    else:
        form = TetrisUserForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

# PRODUCTS VIEWS
class ProductCreateView(LoginRequiredMixin,CreateView):
    model = Product
    template_name = 'product/form.html'
    form_class = ProductForm
    success_url = '/products'

class ProductUpdateView(LoginRequiredMixin,UpdateView):
    model = Product
    template_name = 'product/form.html'
    form_class = ProductForm
    success_url = '/products'
    pk_url_kwarg = 'product_id'

class ProductDeleteView(LoginRequiredMixin,DeleteView):
    model = Product
    success_url = '/products'
    pk_url_kwarg = 'product_id'

class ProductListView(ListView):
    model = Product
    template_name = 'product/all.html'
    context_object_name = 'all_products'

class ProductDetailsView(DetailView):
    model = Product
    template_name = 'product/details.html'
    context_object_name = 'product'
    pk_url_kwarg = 'product_id'

#CATEGORY VIEWS

class CategoryCreateView(LoginRequiredMixin,CreateView):
    model = Category
    template_name = 'category/form.html'
    form_class = CategoryForm
    success_url = '/categories'

class CategoryUpdateView(LoginRequiredMixin,UpdateView):
    model = Category
    template_name = 'category/form.html'
    form_class = CategoryForm
    success_url = '/categories'
    pk_url_kwarg = 'category_id'

class CategoryDeleteView(LoginRequiredMixin,DeleteView):
    model = Category
    success_url = '/categories'
    pk_url_kwarg = 'category_id'

class CategoryListView(ListView):
    model = Category
    template_name = 'category/all.html'
    context_object_name = 'all_categories'

class CategoryDetailsView(DetailView):
    model = Category
    template_name = 'category/details.html'
    context_object_name = 'category'
    pk_url_kwarg = 'category_id'

#PAYMENTS FUNCTIONS

#ORDER FUNCTIONS

@login_required
def create_order(request):
    cart = Cart.objects.get(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)
    
    total_amount = Decimal('0.00')

    for item in cart_items:
        product = item.product
        total_amount += product.price 

    form = OrderForm(request.POST)
    if form.is_valid():
        print("FORM IS VALID")

        with transaction.atomic():

            order = form.save(commit=False)
            order.customer_address = request.user.main_address
            order.total_amount = total_amount
            order.save()

            for item in cart_items:
                Order_Product.objects.create(
                order=order,
                product=item.product,
                ordered_products_quantity=1)

            cart_items.delete()

        create_payment(order.id)
        return redirect('/cart')

    else:
        print("FORM IS INVALID")
        print(form.errors)

    return redirect('/products')


@login_required
def edit_order(request,id) -> HttpResponse:
    order = Order.objects.get(id=id)

    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        formSet = OrderProductFormSet(request.POST, instance=order)
        if form.is_valid() and formSet.is_valid():
            order = form.save()
            formSet.save()
            return redirect('/orders')
    form = OrderForm(instance=order)
    formSet = OrderProductFormSet(instance=order)

    return render(request, 'order/form.html', {'form': form,'formSet': formSet})

@login_required
def get_All_Orders(request) -> HttpResponse:
    orderList = Order.objects.all()
    return render(request,'order/all.html',{'all_orders':orderList})

@login_required
def get_order_details(request,order_id) -> HttpResponse:
    order = Order.objects.get(id=order_id)
    all_orders_by_product = Order_Product.objects.select_related('order','product')
    product_filtered_by_ordered = [x for x in all_orders_by_product if x.order.id == order.id]
    all_products = [{
            **x.product.__dict__, 'ordered_products_quantity': x.ordered_products_quantity} 
            for x in product_filtered_by_ordered
    ]
    payment = Payment.objects.get(order=order)
    return render(request,'order/details.html', {'order':order,'all_products':all_products,'payment':payment})

@login_required
def delete_order(request,order_id) -> HttpResponse:
    order = Order.objects.get(id=order_id)
    order.delete()
    return redirect('/orders')

#CART VIEW FUNCTIONS

@login_required
def add_to_cart(request, product_id) -> HttpResponse:
    product = Product.objects.get(id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart,product=product)

    if not created:
        cart_item.save()

    return redirect('/products')

@login_required
def remove_from_cart(request, product_id) -> HttpResponse:
    product = Product.objects.get(id=product_id)
    cart = Cart.objects.get(user=request.user)
    cart_item = CartItem.objects.get(cart=cart,product=product)
    cart_item.delete()
    return redirect('/cart')


@login_required
def show_cart(request) -> HttpResponse:
    cart = Cart.objects.get_or_create(user=request.user)
    cart = Cart.objects.get(user=request.user)
    cart_item_list = CartItem.objects.filter(cart=cart)
    product_list = []
    for item in cart_item_list:
        product_list.append(item.product)
    
    return render(request,'auxilary/cart.html',{'cart':product_list})


# Payment View 
def create_payment(order_id):
    order = Order.objects.get(id=order_id)
    amount = order.total_amount
    payment_method = "THROUGH_THE_WEBSITE"

    form = PaymentForm()
    payment = form.save(commit=False)
    payment.order = order
    payment.amount = amount
    payment.method = payment_method
    payment.save()


def get_all_payment(request):
    somecode = None

def show_payment_details(request):
    somecode = None

# User Address View






