from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView
from Products.models import Product, Category
from Cart.models import Cart, CartItem
from Orders.models import Order
from UserProfile.models import UserProfile
from Review.models import Review

class HomeView(TemplateView):
    """Render home page template"""
    template_name = 'shop-index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = Product.objects.filter(is_active=True, is_featured=True)[:8]
        context['categories'] = Category.objects.all()[:6]
        return context

class ProductListView(TemplateView):
    """Render product list template"""
    template_name = 'templates/shop-product-list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        products = Product.objects.filter(is_active=True)
        category_slug = self.request.GET.get('category')
        search_query = self.request.GET.get('search')
        
        if category_slug:
            products = products.filter(category__slug=category_slug)
        
        if search_query:
            products = products.filter(
                name__icontains=search_query
            ) | products.filter(
                description__icontains=search_query
            )
        
        context['products'] = products.order_by('-created_at')
        context['categories'] = Category.objects.all()
        context['selected_category'] = category_slug or ''
        context['search_query'] = search_query or ''
        return context

class ProductDetailView(TemplateView):
    """Render product detail template"""
    template_name = 'Products/product_detail.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if 'slug' in kwargs:
            product = get_object_or_404(Product, slug=kwargs['slug'])
        else:
            product = get_object_or_404(Product, pk=kwargs['pk'])
        context['product'] = product
        context['related_products'] = Product.objects.filter(
            category=product.category,
            is_active=True
        ).exclude(id=product.id)[:4]
        return context

class CartView(TemplateView):
    """Render cart template"""
    template_name = 'Cart/cart.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            cart, created = Cart.objects.get_or_create(user=self.request.user)
        else:
            session_key = self.request.session.session_key
            if not session_key:
                self.request.session.create()
                session_key = self.request.session.session_key
            cart, created = Cart.objects.get_or_create(session_key=session_key, user=None)
        
        context['cart'] = cart
        context['cart_items'] = cart.items.all() if cart else []
        return context

class CheckoutView(TemplateView):
    """Render checkout template - frontend will call DRF API"""
    template_name = 'Orders/checkout.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            try:
                cart = Cart.objects.get(user=self.request.user)
                context['cart'] = cart
                context['cart_items'] = cart.items.all()
            except Cart.DoesNotExist:
                context['cart'] = None
                context['cart_items'] = []
        else:
            context['cart'] = None
            context['cart_items'] = []
        return context

class OrderListView(TemplateView):
    """Render order list template - frontend will call DRF API"""
    template_name = 'Orders/order_list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['orders'] = Order.objects.filter(user=self.request.user).order_by('-created_at')
        else:
            context['orders'] = []
        return context

class OrderDetailView(TemplateView):
    """Render order detail template - frontend will call DRF API"""
    template_name = 'Orders/order_detail.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['order'] = Order.objects.get(pk=kwargs['pk'], user=self.request.user)
        else:
            context['order'] = None
        return context

class ProfileView(TemplateView):
    """Render profile template"""
    template_name = 'UserProfile/profile.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            profile, created = UserProfile.objects.get_or_create(user=self.request.user)
            context['profile'] = profile
        else:
            context['profile'] = None
        return context

class ProfileEditView(TemplateView):
    """Render profile edit template"""
    template_name = 'UserProfile/profile_edit.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            profile, created = UserProfile.objects.get_or_create(user=self.request.user)
            context['profile'] = profile
        else:
            context['profile'] = None
        return context

class AboutView(TemplateView):
    """Render about template"""
    template_name = 'templates/about.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context

class ContactView(TemplateView):
    """Render contact template"""
    template_name = 'templates/contact.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context