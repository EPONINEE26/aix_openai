from django.urls import path
from product import views

app_name = 'product'

urlpatterns = [

    path('food/',views.food,name='food'),
    path('meal/',views.meal,name='meal'),
    path('pview/<int:pno>/',views.pview,name='pview'),
    path('cartWrite/<int:pno>/',views.cartWrite,name='cartWrite'),
    path('cart/',views.cart,name='cart'),
    path('order/<int:pno>/',views.order,name='order'),
    path('orderlist/',views.orderlist,name='orderlist'),

]