import json
from pathlib import Path
from django.shortcuts import render

# 관광공사 원본 데이터 읽기
def index(request):
    with open(Path(__file__).resolve().parent/'data'/'places.json', encoding='utf-8-sig') as f:
        places = json.load(f)['response']['body']['items']['item']
    region = request.GET.get('region','')
    if region:
        places = [p for p in places if region in p['addr1']]
    return render(request,'index.html',{'places':places,'region':region})

def menu(request,name):
    if name == '관광지':
        return index(request)
    return render(request,'menu.html',{'name':name})
