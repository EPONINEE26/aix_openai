from django.shortcuts import render
import os


# 메인페이지 연결
def index(request):

    # 이미지 저장 경로
    path = 'C:/workspace/openai/aix_openai/p1207/data'

    # 이미지 목록
    images = []

    # 이미지 파일 확인
    for file in os.listdir(path):

        if file.lower().endswith(('.png','.jpg','.jpeg')):

            images.append(file)

    # 이미지 목록 전달
    context = {'images':images}

    return render(request,'index.html',context)