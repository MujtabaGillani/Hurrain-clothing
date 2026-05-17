from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse
from Products.models import Product
from .models import Review

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    template_name = 'Review/review_form.html'
    fields = ['rating', 'title', 'comment']

    def get_product(self):
        product_id = self.kwargs.get('product_id')
        return get_object_or_404(Product, id=product_id, is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['product'] = self.get_product()
        return context

    def form_valid(self, form):
        product = self.get_product()
        form.instance.product = product
        form.instance.user = self.request.user
        messages.success(self.request, 'Review submitted successfully!')
        return super().form_valid(form)

    def get_success_url(self):
        product = self.get_product()
        return reverse('products:product_detail', kwargs={'slug': product.slug})

class ProductReviewsView(ListView):
    model = Review
    template_name = 'Review/review_list.html'
    context_object_name = 'reviews'
    paginate_by = 10

    def get_queryset(self):
        product_id = self.kwargs.get('product_id')
        product = get_object_or_404(Product, id=product_id)
        return Review.objects.filter(product=product, is_approved=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product_id = self.kwargs.get('product_id')
        context['product'] = get_object_or_404(Product, id=product_id)
        return context
