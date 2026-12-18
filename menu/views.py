from django.shortcuts import render
from .models import MenuItem

DEFAULT_MENU = [
    # Veg Items
    {"name": "Classic Cold Coffee", "category": "Veg", "price": 149.00, "description": "Rich espresso blended with chilled milk and vanilla ice cream."},
    {"name": "Paneer Tikka Grilled Sandwich", "category": "Veg", "price": 179.00, "description": "Spiced cottage cheese, bell peppers, and mint chutney on toasted sourdough."},
    {"name": "Margherita Wood-Fired Flatbread", "category": "Veg", "price": 229.00, "description": "Fresh basil, mozzarella, and house-made San Marzano tomato sauce."},
    {"name": "Creamy Mushroom & Herb Pasta", "category": "Veg", "price": 249.00, "description": "Penne tossed in a velvety garlic-parmesan sauce with sauteed mushrooms."},
    {"name": "Belgian Chocolate Brownie", "category": "Veg", "price": 129.00, "description": "Warm fudgy walnut brownie drizzled with dark chocolate ganache."},
    # Non-Veg Items
    {"name": "Smoked Chicken Club Sandwich", "category": "Non-Veg", "price": 219.00, "description": "Triple-decker toast layered with roast chicken, fried egg, cheese, and lettuce."},
    {"name": "Peri-Peri Chicken Wings (6 pcs)", "category": "Non-Veg", "price": 239.00, "description": "Crispy glazed wings tossed in spicy African bird's eye chili sauce."},
    {"name": "Grilled Chicken Pesto Panini", "category": "Non-Veg", "price": 229.00, "description": "Herb-marinated chicken breast, sundried tomatoes, and basil pesto."},
    {"name": "Classic Chicken Alfredo Pasta", "category": "Non-Veg", "price": 279.00, "description": "Fettuccine pasta with tender grilled chicken strips in a creamy white sauce."},
    {"name": "Spicy Chicken Keema Croissant", "category": "Non-Veg", "price": 189.00, "description": "Flaky butter croissant stuffed with flavorful spiced minced chicken."},
]

def menu_list(request):
    # Automatically add default dishes if the database is empty
    if MenuItem.objects.count() == 0:
        MenuItem.objects.bulk_create([MenuItem(**item) for item in DEFAULT_MENU])

    category = request.GET.get('category', 'All')
    if category in ['Veg', 'Non-Veg']:
        items = MenuItem.objects.filter(category=category)
    else:
        items = MenuItem.objects.all()

    return render(request, 'menu/menu_list.html', {
        'items': items,
        'selected': category,
        'veg_count': MenuItem.objects.filter(category='Veg').count(),
        'nonveg_count': MenuItem.objects.filter(category='Non-Veg').count(),
        'total_count': MenuItem.objects.count(),
    })
