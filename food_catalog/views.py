
from django.shortcuts import (
    render,
    get_object_or_404,
    redirect,
)
from django.contrib import messages
from django.db.models import Q

from .models import Product
from .forms import ProductForm


def product_list(request):
    products = Product.objects.select_related(
        'category',
        'manufacturer',
    )

    search_query = request.GET.get('q', '').strip()

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query)
            | Q(description__icontains=search_query)
        )

    return render(
        request,
        'food_catalog/product_list.html',
        {
            'products': products,
            'search_query': search_query,
        }
    )


def product_detail(request, pk):
    product = get_object_or_404(
        Product.objects.select_related(
            'category',
            'manufacturer',
        ),
        pk=pk,
    )

    return render(
        request,
        'food_catalog/product_detail.html',
        {'product': product}
    )


def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            product = form.save()
            messages.success(
                request,
                'Продукт успешно добавлен!'
            )
            return redirect(
                'product_detail',
                pk=product.pk,
            )
    else:
        form = ProductForm()

    return render(
        request,
        'food_catalog/product_form.html',
        {
            'form': form,
            'title': 'Добавление продукта',
        }
    )


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            instance=product,
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Продукт успешно изменён!'
            )
            return redirect(
                'product_detail',
                pk=product.pk,
            )
    else:
        form = ProductForm(instance=product)

    return render(
        request,
        'food_catalog/product_form.html',
        {
            'form': form,
            'title': 'Редактирование продукта',
        }
    )


def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        messages.success(
            request,
            'Продукт удалён.'
        )
        return redirect('product_list')

    return render(
        request,
        'food_catalog/product_confirm_delete.html',
        {'product': product}
    )
