from django.urls import path
from . import views

app_name = 'review'

urlpatterns = [
    path('product/<int:product_id>/add/', views.ReviewCreateView.as_view(), name='add_review'),
    path('product/<int:product_id>/', views.ProductReviewsView.as_view(), name='product_reviews'),
]
