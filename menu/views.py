from django.shortcuts import render, redirect
from .models import MenuItem

def menu_list(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        price = request.POST.get('price')
        category = request.POST.get('category', 'Veg')
        description = request.POST.get('description', '').strip() or "Freshly crafted house specialty."

        if name and price:
            MenuItem.objects.create(
                name=name,
                price=price,
                category=category,
                description=description
            )
        return redirect('menu_list')

    category = request.GET.get('category', 'All')
    if category in ['Veg', 'Non-Veg']:
        items = MenuItem.objects.filter(category=category).order_by('-id')
    else:
        items = MenuItem.objects.all().order_by('-id')

    return render(request, 'menu/menu_list.html', {
        'items': items,
        'selected': category,
        'veg_count': MenuItem.objects.filter(category='Veg').count(),
        'nonveg_count': MenuItem.objects.filter(category='Non-Veg').count(),
        'total_count': MenuItem.objects.count(),
    })
