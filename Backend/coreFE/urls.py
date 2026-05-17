from django.urls import path, include
from . import views

app_name = 'coreFE'

urlpatterns = [
    # Products URLs - using coreFE views
    path('', views.HomeView.as_view(), name='home'),
    path('products/', views.ProductListView.as_view(), name='product_list'),
    path('products/<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('products/id/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail_by_id'),
    path('search/', views.ProductListView.as_view(), name='search'),
    
    # About URLs
    path('about/', views.AboutView.as_view(), name='about'),
    
    # Contact URLs
    path('contact/', views.ContactView.as_view(), name='contact'),
    
    # Cart URLs
    path('cart/', views.CartView.as_view(), name='cart'),
    path('cart/', include(('Cart.urls', 'cart'))),
    
    # Orders URLs - templates rendered here, API via DRF
    path('orders/checkout/', views.CheckoutView.as_view(), name='checkout'),
    path('orders/', views.OrderListView.as_view(), name='order_list'),
    path('orders/<int:pk>/', views.OrderDetailView.as_view(), name='order_detail'),
    path('orders/api/', include(('Orders.urls', 'orders'))),
    
    # Order API endpoint for frontend
    path('api/orders/', include(('Orders.urls', 'orders'))),
    
    # UserProfile URLs
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('profile/edit/', views.ProfileEditView.as_view(), name='profile_edit'),
    
    # Review URLs
    path('reviews/', include(('Review.urls', 'review'))),
]
