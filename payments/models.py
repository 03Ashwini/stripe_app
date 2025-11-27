from django.db import models

class Order(models.Model):
    product_name = models.CharField(max_length=128)
    quantity = models.PositiveIntegerField()
    amount_cents = models.PositiveIntegerField()  # store in cents
    stripe_session_id = models.CharField(max_length=255, blank=True)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} x{self.quantity} ({'PAID' if self.paid else 'PENDING'})"
