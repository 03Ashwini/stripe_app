from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.conf import settings
from .models import Order
from .products import PRODUCTS, get_product
import stripe
from django.conf import settings




stripe.api_key = settings.STRIPE_SECRET_KEY




def home(request):
    """Show products and paid orders."""
    paid_orders = Order.objects.filter(paid=True).order_by('-created_at')
    context = {
        'products': PRODUCTS,
        'orders': paid_orders,
        'stripe_public_key': settings.STRIPE_PUBLISHABLE_KEY,

    }
    return render(request, 'payments/home.html', context)


@require_POST
def create_checkout(request):
    """Create a DB order (unpaid) then create a Stripe Checkout Session and redirect."""
    try:
        product_id = int(request.POST.get('product_id'))
        quantity = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        return redirect('payments:home')

    product = get_product(product_id)
    if not product or quantity < 1:
        return redirect('payments:home')

    amount = product['price_cents'] * quantity

    # create order record (PENDING)
    order = Order.objects.create(
        product_name=product['name'],
        quantity=quantity,
        amount_cents=amount,
        paid=False,
    )

    # create Stripe Checkout session
    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': product['name']},
                'unit_amount': product['price_cents'],
            },
            'quantity': quantity,
        }],
        mode='payment',
        success_url=request.build_absolute_uri(f"/success/{order.id}/"),
        cancel_url=request.build_absolute_uri('/'),
    )

    order.stripe_session_id = checkout_session.id or ''
    order.save()

    return redirect(checkout_session.url, code=303)


def payment_success(request, order_id):
    """Verify Stripe session and mark order paid if payment is successful.
    Idempotent: checks order.paid to prevent duplicates on refresh.
    """
    order = get_object_or_404(Order, id=order_id)

    if order.paid:
        # already marked paid; simply redirect back to home
        return redirect('payments:home')

    try:
        session = stripe.checkout.Session.retrieve(order.stripe_session_id)
        payment_status = getattr(session, 'payment_status', None)
    except Exception:
        payment_status = None

    if payment_status == 'paid':
        order.paid = True
        order.save()

    return redirect('payments:home')
