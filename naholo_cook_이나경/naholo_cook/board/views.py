from django.shortcuts import render
from board.models import Board

# 추천 요리 목록
def blist(request):
    if request.method == "GET":
        qs = Board.objects.all().order_by('-bno')
        context = {'list' : qs}
        return render(request, 'blist.html', context)
    elif request.method == "POST":
        bno = request.POST.get('bno')
        qs = Board.objects.get(bno=bno) # 해당 요리 번호의 상세 정보 조회
        context = {'board' : qs} # 조회한 추천 요리 상세 정보 전달
    else :
        qs = Board.objects.all().order_by('-bno')
        context = {'list' : qs}
        return render(request, 'blist.html', context)
    
# 추천 요리 상세 보기
def bview(request):
    if request.method == "GET":
        bno = request.GET.get('bno')
        qs = Board.objects.get(bno=bno)
        context = {'board': qs}
        return render(request, 'bview.html', context)
    elif request.method == "POST":
        bno = request.POST.get('bno')
        qs = Board.objects.get(bno=bno)
        context = {'board' : qs}
        return render(request, 'bview.html', context)
    else : 
        qs = Board.objects.all().order_by('-bno')
        context = {"list" : qs}
        return render(request, 'blist.html', context)

# 추천 요리 저장
def bsave(request):  # 추천받은 요리 2개의 사진 주소와 상세 정보를 DB에 저장하기 위한 함수
    temp = 0  # 저장 전 상태와 저장 성공 및 정보 부족 상태를 구분하기 위해 초기값 지정

    if request.method == "GET":  
        # 저장 초기 상태인 0을 bsave.html에 전달하기 위해 지정
        context = {'temp' : temp}  
        return render(request, 'bsave.html', context)  

    elif request.method == "POST":  
        # 이전 추천 페이지에서 세션에 보관한 요리 정보를 다시 가져오기 위해 사용
        recipes = request.session.get('recipes')  
        # 추천 요리 정보가 존재하고 저장할 요리가 정확히 2개인지 확인하기 위해 사용
        if recipes and len(recipes) == 2:  
            # 추천 요리 2개의 정보를 각각 하나씩 DB에 저장하기 위해 반복문 사용
            for recipe in recipes:  
                Board.objects.create(  
                    btitle=recipe['btitle'],  
                    bcontent=recipe['bcontent'],  
                    bfile=recipe['bfile'],  
                    bmatch=recipe['bmatch'],  
                    btime=recipe['btime'],  
                    bkcal=recipe['bkcal'],  
                    bingredient=recipe['bingredient'],  
                    bneed=recipe['bneed'],  
                    brecipe=recipe['brecipe']  
                )
            temp = 1  # 반복문에서 요리 2개의 저장이 모두 끝난 후 저장 성공 상태를 전달하기 위해 지정

        else: 
            # 의미: 저장 상태값을 2로 변경 / 이유: HTML에서 추천 요리 정보 부족 안내 문구 출력 
            temp = 2  
        context = {'temp' : temp}  # 저장 성공 또는 정보 부족 상태를 bsave.html에서 구분하기 위해 전달
        return render(request, 'bsave.html', context)  # temp 값에 해당하는 저장 결과를 화면에 출력하기 위해 사용

    else:  # 의미: GET과 POST 이외의 요청 처리 / 이유: 다른 요청에도 반환값 지정
        qs = Board.objects.all().order_by('-bno')  
        context = {'list' : qs}  
        return render(request, 'blist.html', context)  