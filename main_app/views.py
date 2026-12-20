from django.http.response import HttpResponse
from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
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


    




