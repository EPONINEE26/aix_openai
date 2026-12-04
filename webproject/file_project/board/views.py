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


# def bopeni(request):
    # open ai api 모델 전달
    # response
    # ajax 사용 
    
    
    
    
    
    
    
    
    
    
    
