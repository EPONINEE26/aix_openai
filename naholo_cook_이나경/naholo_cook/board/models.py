from django.db import models

class Board(models.Model):
    bno = models.AutoField(primary_key=True)
    btitle = models.CharField(max_length=200)
    bcontent = models.TextField()
    # CharField : 목록과 상세 페이지에 표시할 요리 사진 주소 저장
    bfile = models.CharField(max_length=1000)
    # IntegerField : 재료 일치율을 소수점 없는 숫자로 저장
    bmatch = models.IntegerField()
    # IntegerField : 조리 소요 시간을 분 단위의 정수로 저장
    btime = models.IntegerField()
    # IntegerField : 칼로리를 소수점 없는 숫자로 저장
    bkcal = models.IntegerField()
    # TextField : 현재 보유한 식재료 목록 저장    
    bingredient = models.TextField()
    # TextField : 추가로 필요한 식재료 목록 저장
    bneed = models.TextField()
    # TextField : 요리 만드는 방법 및 조리 순서 저장
    brecipe = models.TextField()
    bdate = models.DateTimeField(auto_now=True,blank=True)

    def __str__(self):
        return f'{self.bno},{self.btitle},{self.bfile},{self.btime},{self.bdate}'
    
    
    
    
    
    
    
    
    