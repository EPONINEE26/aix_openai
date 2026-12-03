from django.shortcuts import render

def bopeni(request):
    # open ai api 모델 전달
    # response 로 받아 처리
    # json 형태로 보냄 
    return 'response.output_text'

def blist(request):
    return render(request, 'blist.html')