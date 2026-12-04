from django.db import models

# 고객센터 문의 저장
class Inquiry(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

# 커뮤니티 게시글 저장
class Board(models.Model):
    bno = models.AutoField(primary_key=True)
    category = models.CharField(max_length=30)
    nickname = models.CharField(max_length=30)
    btitle = models.CharField(max_length=200)
    bcontent = models.TextField()
    bdate = models.DateTimeField(auto_now_add=True)
