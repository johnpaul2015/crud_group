from django.shortcuts import render, redirect, get_object_or_404
from .models import Product


# DELETE PRODUCT

def product_delete(request, id):

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':

        product.delete()

        return redirect('product_list')

    return render(
        request,
        'products/product_confirm_delete.html',
        {'product': product}
    )
