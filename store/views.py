from django.shortcuts import render,get_object_or_404,redirect
from . models import Item,Order,OrderItem

# Create your views here.

def item_list(request):
    items = Item.objects.all()
    return render(request,'store/home.html',{'items':items})

def add_to_cart(request,item_id):
    item = get_object_or_404(item,id=item_id)
    order,created=Order.objects.get_or_create(is_paid=False)  
    order_item,created = OrderItem.objects.get_or_create(order=order,item=item)
    order_item.quantity +=1
    order_item.save()

    return redirect('cart')

def cart(request):
    order=Order.objects.filter(is_paid=False).first()
    if order:
        order_items = OrderItem.objects.filter(order=order)

    else:
        order_items = []
    return render(request,'store/cart.html',{'order_items':order_items})              
