from django.contrib import admin
from product.models import Product, Cart, Order

# 상품정보 관리자 등록
admin.site.register(Product)

# 장바구니 관리자 등록
admin.site.register(Cart)

# 주문정보 관리자 등록
admin.site.register(Order)