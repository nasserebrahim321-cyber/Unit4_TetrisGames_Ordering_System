# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),

    #paths for products
    path('products/new/',views.ProductCreateView.as_view()),
    path('products',views.ProductListView.as_view()),
    path('products/<int:product_id>/edit/',views.ProductUpdateView.as_view()),
    path('products/<int:product_id>/details/',views.ProductDetailsView.as_view()),
    path('products/<int:product_id>/delete/',views.ProductDeleteView.as_view()),

    #paths for categories
    path('categories/new/',views.CategoryCreateView.as_view()),
    path('categories',views.CategoryListView.as_view()),
    path('categories/<int:category_id>/edit/',views.CategoryUpdateView.as_view()),
    path('categories/<int:category_id>/details/',views.CategoryDetailsView.as_view()),
    path('categories/<int:category_id>/delete/',views.CategoryDeleteView.as_view()),

    #paths for payments
    path('payments/new/',views.CategoryCreateView.as_view()),
    path('payments',views.CategoryListView.as_view()),
    path('payments/<int:payment_id>/edit/',views.CategoryUpdateView.as_view()),
    path('payments/<int:payment_id>/details/',views.CategoryDetailsView.as_view()),
    path('payments/<int:payment_id>/delete/',views.CategoryDeleteView.as_view()),

    #paths for order
    path('orders/new/',views.create_order),
    path('orders',views.get_All_Orders),
    path('orders/<int:order_id>/edit/',views.edit_order),
    path('orders/<int:order_id>/details/',views.get_order_details),
    path('orders/<int:order_id>/delete/',views.delete_order),

    #paths for cart
    path('cart/<int:product_id>/new',views.add_to_cart),
    path('cart',views.show_cart),
    path('cart/<int:product_id>/remove',views.remove_from_cart),

    #paths for user addresses

    
]

