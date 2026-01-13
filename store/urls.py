from django.urls import path
from . import views

urlpatterns = [
    path('',views.item_list,name='home'),
    path('add-to-cart/<int:item_id>/',views.add_to_cart,name='add_to_cart'),
    path('cart/',views.cart,name='cart'),
]