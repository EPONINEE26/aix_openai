from django.db import models
from member.models import Member


# 사용후기 테이블
class Board(models.Model):

    bno = models.AutoField(primary_key=True)
    btitle = models.CharField(max_length=100)
    bcontent = models.TextField()
    bdate = models.DateTimeField(auto_now_add=True)
    bhit = models.IntegerField(default=0)
    bfile = models.ImageField(upload_to='board/',blank=True)
    bgroup = models.IntegerField(default=0)
    bstep = models.IntegerField(default=0)
    bindent = models.IntegerField(default=0)
    member = models.ForeignKey(Member,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.bno},{self.btitle},{self.bdate}'