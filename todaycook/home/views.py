from django.shortcuts import render
from recipe.models import Recipe


# 메인페이지 연결 및 추천 요리 조회
def index(request):

    recipes = Recipe.objects.all()[:6]

    context = {'recipes':recipes}

    return render(request,'index.html',context)