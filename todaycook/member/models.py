from django.db import models


class Member(models.Model):

    id = models.CharField(max_length=100,primary_key=True)  # 아이디
    pw = models.CharField(max_length=100)  # 비밀번호
    nickname = models.CharField(max_length=100)  # 닉네임
    mdate = models.DateTimeField(auto_now_add=True)  # 회원가입일

    def __str__(self):
        return f'{self.id},{self.nickname},{self.mdate}'