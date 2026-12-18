from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem

def menu_list(request):
    if request.method == 'POST':
        item_id = request.POST.get('item_id')
        name = request.POST.get('name', '').strip()
        price = request.POST.get('price')
        category = request.POST.get('category', 'Veg')

        if name and price:
            if item_id:
                item = get_object_or_404(MenuItem, pk=item_id)
                item.name = name
                item.price = price
                item.category = category
                item.save()
            else:
                MenuItem.objects.create(
                    name=name,
                    price=price,
                    category=category
                )
        return redirect('menu_list')

    category = request.GET.get('category', 'All')
    if category in ['Veg', 'Non-Veg']:
        items = MenuItem.objects.filter(category=category).order_by('id')
    else:
        items = MenuItem.objects.all().order_by('id')

    return render(request, 'menu/menu_list.html', {
        'items': items,
        'selected': category,
        'veg_count': MenuItem.objects.filter(category='Veg').count(),
        'nonveg_count': MenuItem.objects.filter(category='Non-Veg').count(),
        'total_count': MenuItem.objects.count(),
    })

def delete_item(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    item.delete()
    return redirect('menu_list')
