from Cart.models import Cart

def cart_context(request):
    """Add cart information to all templates"""
    cart = None
    cart_items = []
    
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            cart_items = cart.items.all()
        except Cart.DoesNotExist:
            pass
    else:
        session_key = request.session.session_key
        if session_key:
            try:
                cart = Cart.objects.get(session_key=session_key, user=None)
                cart_items = cart.items.all()
            except Cart.DoesNotExist:
                pass
    
    return {
        'cart': cart,
        'cart_items': cart_items,
    }
