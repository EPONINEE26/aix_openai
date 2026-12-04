from django.db import models

# 고객센터 문의 저장
class Inquiry(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
