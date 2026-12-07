from django.db import models
from member.models import Member


# 상품 테이블
class Product(models.Model):

    pno = models.AutoField(primary_key=True)
    pname = models.CharField(max_length=100)
    pcategory = models.CharField(max_length=30)
    pprice = models.IntegerField(default=0)
    pstock = models.IntegerField(default=0)
    pcontent = models.TextField()
    pfile = models.ImageField(upload_to='product/',blank=True)
    pdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.pno},{self.pname},{self.pprice},{self.pdate}'


# 장바구니 테이블
class Cart(models.Model):

    cno = models.AutoField(primary_key=True)
    member = models.ForeignKey(Member,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    amount = models.IntegerField(default=1)
    cdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.cno},{self.member.id},{self.product.pname},{self.amount},{self.cdate}'


# 주문 테이블
class Order(models.Model):

    ono = models.AutoField(primary_key=True)
    member = models.ForeignKey(Member,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    amount = models.IntegerField(default=1)
    total = models.IntegerField(default=0)
    address = models.CharField(max_length=300)
    status = models.CharField(max_length=30,default='주문접수')
    odate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.ono},{self.member.id},{self.product.pname},{self.total},{self.status},{self.odate}'