from django.shortcuts import render
from django.http import JsonResponse
import os
import base64
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from openai import OpenAI, APIError

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / '.env')
api_key=os.getenv('open_ai_key')

from django.shortcuts import render
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / '.env')
api_key = os.getenv('open_ai_key')

def blist(request):
    # 게시판 화면 출력
    return render(request, 'blist.html')


def bopeni(request):
    # 기존 이미지 분석 화면 주소에서 게시판 출력
    return render(request, 'blist.html')


def ajax_data(request):
    try:
        # AJAX의 bfile에 담긴 이미지 데이터 문자열 받기
        image_url = request.POST['bfile']

        # 첨부 이미지 분석 요청
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model='gpt-5.6',
            input=[
                {
                    'role': 'user',
                    'content': [
                        {
                            'type': 'input_text',
                            'text': '첨부 이미지를 한국어 두 문장으로 설명해 줘.'
                        },
                        {
                            'type': 'input_image',
                            'image_url': image_url,
                            'detail': 'low'
                        }
                    ]
                }
            ]
        )

    except Exception as e:
        print(f'에러코드:{e}')
        return render(request, 'bopenai.html', status=500)

    # 분석 결과만 AJAX 응답으로 반환
    result = response.output_text
    return render(request, 'bopenai.html', {'result': result})











# 게시판 화면 출력
# def blist(request):
#     return render(request, 'blist.html')


# 첨부 이미지 분석
# def bopeni(request):

#     # GET : 게시판 페이지 접속
#     if request.method == 'GET':
#         return render(request, 'blist.html')

#     # POST : 이미지 첨부 및 분석
#     else:
#         # 첨부 이미지 파일 가져오기
#         bfile = request.FILES['bfile']

#         # 이미지 파일 Base64 변환
#         img_base64 = base64.b64encode(bfile.read()).decode('utf-8')

#         # OpenAI API 연결
#         client = OpenAI(api_key=api_key)

#         # 첨부 이미지 분석 요청
#         response = client.responses.create(
#             model='gpt-5.6',
#             input=[
#                 {
#                     'role':'user',
#                     'content':[
#                         {
#                             'type':'input_text',
#                             'text':'첨부 이미지를 한국어로 분석해줘.'
#                         },
#                         {
#                             'type':'input_image',
#                             'image_url':'data:' + bfile.content_type + ';base64,' + img_base64
#                         }
#                     ]
#                 }
#             ]
#         )

#         # 이미지 분석 결과 전달
#         context = {'result':response.output_text}
#         return render(request, 'blist.html', context)


# AJAX 데이터 처리
# def ajax_data(request):
#     result = request.POST.get('result')
#     context = {'result':result}
#     return JsonResponse(context)


# def blist(request):
#     return render(request, 'blist.html')

# def bopeni(request):
#     try:
#         # 첨부 파일 가져오기
#         bfile = request.FILES['bfile']
#         img_base64 = base64.b64encode(bfile.read()).decode('utf-8')

#         # 첨부 이미지 분석 요청
#         client = OpenAI(api_key=api_key)
#         response = client.responses.create(
#             model='gpt-5.6',
#             input=[
#                 {
#                     'role': 'user',
#                     'content': [
#                         {
#                             'type': 'input_text',
#                             'text': '첨부 이미지를 한국어 두 문장으로 설명해 줘.'
#                         },
#                         {
#                             'type': 'input_image',
#                             'image_url': 'data:' + bfile.content_type + ';base64,' + img_base64
#                         }
#                     ]
#                 }
#             ]
#         )

#     except Exception as e:
#         print(f'에러코드:{e}')
#         return render(request, 'blist.html')

#     # 분석 결과를 첨부 칸 아래에 표시
#     result = response.output_text
#     return render(request, 'blist.html', {'result': result})


# def ajax_data(request):
#     return render(request, 'blist.html')

