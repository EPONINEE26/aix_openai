from django.shortcuts import render
from recipe.models import Recipe, RecipeItem


# 요리추천 페이지
def recommend(request):

    if request.method == 'GET':
        return render(request,'recommend.html')

    else:

        context = {
            'error':'이미지 분석 기능 연결이 필요합니다.'
        }

        return render(request,'recommend.html',context)


# 식재료에 따른 요리추천
def rlist(request):

    if request.method == 'GET':
        return render(request,'recommend.html')

    else:

        # 입력 식재료 전달
        food = request.POST.get('food','')

        # 쉼표 기준 식재료 분리
        foods = food.split(',')

        # 전체 레시피 검색
        qs = Recipe.objects.all()

        result = []
        scores = []

        # 레시피별 식재료 확인
        for recipe in qs:

            count = 0

            items = RecipeItem.objects.filter(
                recipe=recipe
            )

            # 보유 식재료와 필요 식재료 비교
            for item in items:

                for name in foods:

                    if item.food == name.strip():

                        count = count + 1
                        break

            # 일치하는 레시피 저장
            if count > 0:

                result.append(recipe)
                scores.append(count)

        # 추천 요리 목록
        recommend_list = []

        # 식재료 일치 개수가 높은 요리 최대 2개 선택
        for i in range(2):

            if scores:

                score = max(scores)
                index = scores.index(score)

                recommend_list.append(result[index])

                result.pop(index)
                scores.pop(index)

        context = {'list':recommend_list}

        return render(request,'rlist.html',context)


# 레시피 상세보기
def rview(request,rno):

    recipe = Recipe.objects.get(rno=rno)

    items = RecipeItem.objects.filter(
        recipe=recipe
    )

    context = {
        'recipe':recipe,
        'items':items
    }

    return render(request,'rview.html',context)