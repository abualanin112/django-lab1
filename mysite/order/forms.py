from django import forms
from .models import Order
from product.models import Product

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['user_name', 'email', 'address', 'product', 'product_quantity']
        help_texts = {
            'user_name': 'Enter your full name as it should appear on the order.',
            'email': 'We’ll send your order confirmation to this email.',
            'address': 'Enter the full delivery address.',
            'product': 'Select the product you wish to order.',
            'product_quantity': 'Enter how many units of this product you want.',
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not forms.EmailField().clean(email):
            raise forms.ValidationError("Please enter a valid email address.")
        return email

    def clean_product_quantity(self):
        product_quantity = self.cleaned_data.get('product_quantity')
        product = self.cleaned_data.get('product')

        if product and product_quantity is not None:
            if product_quantity <= 0:
                raise forms.ValidationError("Quantity must be a positive number.")
            if product_quantity > product.quantity:
                raise forms.ValidationError(f"Only {product.quantity} items available for {product.name}.")
        return product_quantity
