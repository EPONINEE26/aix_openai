from django.db import models


# 레시피 테이블
class Recipe(models.Model):

    rno = models.AutoField(primary_key=True)
    rname = models.CharField(max_length=100)
    rlevel = models.CharField(max_length=20)
    rtime = models.IntegerField(default=0)
    serving = models.IntegerField(default=1)
    rcontent = models.TextField()
    rfile = models.ImageField(upload_to='recipe/',blank=True)
    rsource = models.CharField(max_length=500)
    rdate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.rno},{self.rname},{self.rtime},{self.rdate}'


# 레시피 식재료 테이블
class RecipeItem(models.Model):

    ino = models.AutoField(primary_key=True)
    recipe = models.ForeignKey(Recipe,on_delete=models.CASCADE)
    food = models.CharField(max_length=100)
    amount = models.CharField(max_length=50)
    unit = models.CharField(max_length=20)
    idate = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.ino},{self.recipe.rname},{self.food},{self.amount},{self.unit},{self.idate}'