from django.shortcuts import render
from django.http import JsonResponse
import os
import base64
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from openai import OpenAI, APIError

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR.parent.parent / '.env')  
api_key=os.getenv('open_ai_key')

def blist(request):
    # 게시판 화면 출력
    return render(request, 'blist.html')


# def bopeni(request):
    # open ai api 모델 전달
    # response
    # ajax 사용 
    
from django.shortcuts import render
from django.http import JsonResponse
import os
import base64
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / '.env')
api_key = os.getenv('open_ai_key')


def blist(request):
    return render(request, 'blist.html')


def bopeni(request):
    # open ai api 모델 전달
    # response
    # ajax 사용

    # GET: 파일 첨부 화면 출력
    if request.method == 'GET':
        return render(request, 'blist.html')

    try:
        # POST: 첨부 파일 가져오기
        bfile = request.FILES['bfile']
        img_base64 = base64.b64encode(bfile.read()).decode('utf-8')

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
                            'image_url': 'data:' + bfile.content_type + ';base64,' + img_base64
                        }
                    ]
                }
            ]
        )
    except Exception as e:
        print(f'에러코드:{e}')
        return render(request, 'blist.html')

    # 분석문을 게시판에 전달. 게시판에서 이 값으로 AJAX 실행
    context = {'result': response.output_text}
    return render(request, 'blist.html', context)


def ajax_data(request):
    # AJAX가 보낸 분석문을 JSON으로 반환
    result = request.POST.get('result')
    context = {'result': result}
    return JsonResponse(context)    
    
    
    
    
    
    
    
    
    
