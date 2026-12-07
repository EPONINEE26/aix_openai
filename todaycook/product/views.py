from django.shortcuts import render, redirect
from product.models import Product, Cart, Order
from member.models import Member


# 식재료 목록
def food(request):

    qs = Product.objects.filter(pcategory='식재료')

    context = {'list':qs}
    return render(request,'food.html',context)


# 밀키트 목록
def meal(request):

    qs = Product.objects.filter(pcategory='밀키트')

    context = {'list':qs}
    return render(request,'meal.html',context)


# 상품 상세보기
def pview(request,pno):

    qs = Product.objects.get(pno=pno)

    context = {'product':qs}
    return render(request,'pview.html',context)


# 장바구니 등록
def cartWrite(request,pno):

    # 로그인 여부 확인
    if not request.session.get('session_id'):
        return redirect('/member/login/')

    if request.method == 'POST':

        member = Member.objects.get(
            id=request.session['session_id']
        )

        product = Product.objects.get(pno=pno)

        # 구매 수량 전달
        try:
            amount = int(request.POST.get('amount'))

        except Exception:
            amount = 0

        # 구매 가능 수량 확인
        if amount > 0 and amount <= product.pstock:

            Cart.objects.create(
                member=member,
                product=product,
                amount=amount
            )

    return redirect('/product/cart/')


# 장바구니 목록
def cart(request):

    if not request.session.get('session_id'):
        return redirect('/member/login/')

    member = Member.objects.get(
        id=request.session['session_id']
    )

    qs = Cart.objects.filter(member=member)

    context = {'list':qs}
    return render(request,'cart.html',context)


# 상품 주문
def order(request,pno):

    if not request.session.get('session_id'):
        return redirect('/member/login/')

    product = Product.objects.get(pno=pno)

    # 주문 페이지 연결
    if request.method == 'GET':

        context = {'product':product}
        return render(request,'order.html',context)

    # 주문정보 전달
    else:

        member = Member.objects.get(
            id=request.session['session_id']
        )

        try:
            amount = int(request.POST.get('amount'))

        except Exception:
            amount = 0

        address = request.POST.get('address')

        # 주문 가능 여부 확인
        if amount <= 0 or amount > product.pstock or not address:

            context = {
                'product':product,
                'temp':0
            }

            return render(request,'order.html',context)

        # 총 주문금액 계산
        total = product.pprice * amount

        # 주문정보 저장
        Order.objects.create(
            member=member,
            product=product,
            amount=amount,
            total=total,
            address=address
        )

        # 상품 재고 차감
        product.pstock = product.pstock - amount
        product.save()

        # 주문 상품의 장바구니 기록 삭제
        Cart.objects.filter(
            member=member,
            product=product
        ).delete()

        return redirect('/product/orderlist/')


# 주문내역 및 배송조회
def orderlist(request):

    if not request.session.get('session_id'):
        return redirect('/member/login/')

    member = Member.objects.get(
        id=request.session['session_id']
    )

    qs = Order.objects.filter(
        member=member
    ).order_by('-ono')

    context = {'list':qs}
    return render(request,'orderlist.html',context)