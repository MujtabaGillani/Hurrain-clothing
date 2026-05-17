from rest_framework import serializers
from .models import Order, OrderItem
from Products.models import Product

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'quantity', 'price', 'subtotal']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'user', 'first_name', 'last_name', 'email', 'phone',
            'address', 'city', 'state', 'zip_code', 'country', 'status', 'payment_status',
            'subtotal', 'shipping', 'tax', 'total', 'notes', 'items', 'created_at', 'updated_at'
        ]
        read_only_fields = ['order_number', 'created_at', 'updated_at']

class OrderCreateSerializer(serializers.ModelSerializer):
    items = serializers.ListField(
        child=serializers.DictField(),
        write_only=True
    )
    
    class Meta:
        model = Order
        fields = [
            'first_name', 'last_name', 'email', 'phone', 'address', 'city',
            'state', 'zip_code', 'country', 'notes', 'items'
        ]
    
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        user = self.context['request'].user if self.context['request'].user.is_authenticated else None
        
        # Generate order number
        import random
        import string
        order_number = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
        
        # Calculate totals from items
        subtotal = sum(item['price'] * item['quantity'] for item in items_data)
        shipping = 10.00
        tax = subtotal * 0.1
        total = subtotal + shipping + tax
        
        order = Order.objects.create(
            user=user,
            order_number=order_number,
            subtotal=subtotal,
            shipping=shipping,
            tax=tax,
            total=total,
            **validated_data
        )
        
        # Create order items
        for item_data in items_data:
            product = Product.objects.get(id=item_data['product_id'])
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item_data['quantity'],
                price=item_data['price'],
                subtotal=item_data['price'] * item_data['quantity']
            )
        
        return order
