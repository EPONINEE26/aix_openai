import json
from pathlib import Path
from django.shortcuts import render, redirect
from home.models import Inquiry, Board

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
    if name == '여행 후기' or name == '커뮤니티':
        return redirect('/community/')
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

# 커뮤니티 게시판 분류
categories = ['여행 후기', '여행 정보 공유', '여행 질문·답변', '자유게시판', '여행 동행']

# 게시글 목록 및 분류 검색
def community(request):
    category = request.GET.get('category', '')
    boards = Board.objects.all().order_by('-bno')
    if category in categories:
        boards = boards.filter(category=category)
    return render(request, 'community.html', {'boards':boards, 'categories':categories, 'category':category})

# 게시글 작성 및 저장
def bwrite(request):
    category = request.GET.get('category', '여행 후기')
    if request.method == 'POST':
        category = request.POST.get('category', '')
        nickname = request.POST.get('nickname', '').strip()
        btitle = request.POST.get('btitle', '').strip()
        bcontent = request.POST.get('bcontent', '').strip()
        if category not in categories or not nickname or not btitle or not bcontent or len(nickname)>30 or len(btitle)>200 or len(bcontent)>5000:
            return render(request, 'bwrite.html', {'categories':categories, 'category':category, 'nickname':nickname, 'btitle':btitle, 'bcontent':bcontent, 'error':'필수 입력값과 글자 수를 확인해 주세요.'})
        board = Board.objects.create(category=category, nickname=nickname, btitle=btitle, bcontent=bcontent)
        return redirect('/community/view/'+str(board.bno)+'/')
    return render(request, 'bwrite.html', {'categories':categories, 'category':category})

# 게시글 상세 조회
def bview(request,bno):
    boards = Board.objects.filter(bno=bno)
    if not boards.exists():
        return redirect('/community/')
    board = boards[0]
    return render(request, 'bview.html', {'board':board})
