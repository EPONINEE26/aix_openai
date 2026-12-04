import json
from pathlib import Path
from django.shortcuts import render, redirect
from home.models import Inquiry

# 관광공사 원본 데이터 읽기
def index(request):
    with open(Path(__file__).resolve().parent/'data'/'places.json', encoding='utf-8-sig') as f:
        places = json.load(f)['response']['body']['items']['item']
    region = request.GET.get('region','')
    if region:
        places = [p for p in places if region in p['addr1']]
    return render(request,'index.html',{'places':places,'region':region})

def place(request):
    with open(Path(__file__).resolve().parent/'data'/'places.json', encoding='utf-8-sig') as f:
        places = json.load(f)['response']['body']['items']['item']
    region = request.GET.get('region','')
    if region:
        places = [p for p in places if region in p['addr1']]
    return render(request,'place.html',{'places':places,'region':region})

def menu(request,name):
    if name == '관광지':
        return place(request)
    return render(request,'menu.html',{'name':name})

# 고객센터 화면
def support(request):
    return render(request, 'support.html')

# 공지사항 화면
def notice(request):
    return render(request, 'notice.html')

# 자주 묻는 질문 화면
def faq(request):
    return render(request, 'faq.html')

# 문의 등록 및 저장
def inquiry(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        if not title or not content or len(title) > 200 or len(content) > 5000:
            return render(request, 'inquiry.html', {'error': '제목과 내용을 입력하고 글자 수를 확인해 주세요.', 'title': title, 'content': content})
        Inquiry.objects.create(title=title, content=content)
        return redirect('/support/inquiry/?saved=1')
    return render(request, 'inquiry.html', {'saved': request.GET.get('saved') == '1'})
