from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import OrderForm
from django.contrib import messages

@login_required
def create_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Order created successfully!")
                return redirect('order_success') # Assuming you'll have a success page
            except Exception as e:
                messages.error(request, f"Error creating order: {e}")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = OrderForm()
    return render(request, 'order/create_order.html', {'form': form})

def order_success(request):
    return render(request, 'order/order_success.html')
