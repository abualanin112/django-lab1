from django.db import models
from product.models import Product
from django.core.exceptions import ValidationError

class Order(models.Model):
    user_name = models.CharField(
        max_length=100,
        help_text="Enter your full name as it should appear on the order."
    )
    email = models.EmailField(
        help_text="We’ll send your order confirmation to this email."
    )
    address = models.CharField(
        max_length=255,
        help_text="Enter the full delivery address."
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        help_text="Select the product you wish to order."
    )
    product_quantity = models.PositiveIntegerField(
        help_text="Enter how many units of this product you want."
    )

    def clean(self):
        """
        Custom validation to ensure the requested quantity
        does not exceed available stock.
        """
        if self.product and self.product_quantity is not None:
            if self.product_quantity > self.product.quantity:
                raise ValidationError({
                    "product_quantity": f"Only {self.product.quantity} items available for {self.product.name}."
                })

    def save(self, *args, **kwargs):
        """
        Override save to reduce product stock after successful order.
        """
        self.full_clean()  # Run validation before saving
        self.product.quantity -= self.product_quantity
        if self.product.quantity < 0:
            raise ValidationError("Insufficient stock for this product.")
        self.product.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user_name} - {self.product.name} ({self.product_quantity})"
