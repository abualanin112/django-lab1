from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'image', 'quantity']
        help_texts = {
            'name': 'Enter the name of the product.',
            'price': 'Enter the price of the product (must be positive).',
            'image': 'Upload an image for the product.',
            'quantity': 'Enter the available quantity of the product (must be positive).',
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price <= 0:
            raise forms.ValidationError("Price must be a positive number.")
        return price
