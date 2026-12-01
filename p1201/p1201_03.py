import os 
import time
import openai
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

# 파인다이닝 (Pydantic, moderatioin : 정해진 틀 답변, 제약조건 및 제한을 두는 것을 moderation)
# Pydantic-> 기업형 LLM 리턴 형태를 지정해서 받을 수 있도골 구성 
# field : 제약조건을 넣는 구문 

# 정해진 데이터 구조로 리턴 해달라는 요청 
# Field 를 이용해서 각 필드의 대한 설명과 제약조건을 지정 
# ge: 크거나 같음,  le:작거나 같음, min_length:최소길이, max_length:최대길이
# 변수:타입=제약조건 (변수를 정의하는 것)

class Activity(BaseModel):
    title : str = Field(description="활동 이름")
    minutes : int = Field(ge=5,le=30,description="5분이상 30분이하의 활동 시간(분)")
    materials : list[str] = Field(description="준비물 목록")
    steps : list[str] = Field(
        min_length=2,
        max_length=4, 
        description="순서대로 수행할 2~4개의 활동 단계",        
    )
    safety_note : str = Field(description="안전과 개인정보 보호 안내")



class LessionPlan(BaseModel):
    grade : str = Field(description="학습 대상 학년")
    topic : str = Field(description="학습 주제")
    objective : str = Field(description="관찰 가능한 학습 목표")
    activities : list[Activity] = Field(
        min_length=2,
        max_length=2,
        description="정확히 두개의 수업 활동", 
    )
    exit_ticket : str = Field(description="학습 확인을 위한 마무리 질문")

# ====================================================
# 1. 파일 불러오기
load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

# =====================================================

# 2. 모더레이션 : 사용자 입력에 위험하거나 부적절한 내용이 있는지 확인 
def is_flagged(text:str) -> bool: # 리턴타입이 bool 타입으로 리턴. 작성해도 되고 안 해도 됨
# def is_flagged(text:str):
# def is_flagged(text) -> bool:
    # 사용자 입력 체크
    try :                                   # 모욕, 혐오발언, 폭력적 글, 성적, 자살, 불법행위 등등 체크 
        moderation = client.moderations.create(
            model='omni-moderation-latest', # 모더레이션 모델 : Openai 에서 제공
            input=text
        )
        
    except Exception as e:
        print(f'에러코드 : {e}')
        raise RuntimeError('모더레이션 체크 실패')
    return moderation.results[0].flagged # 위험한 내용이 있으면 True, 아니면 False, True 이면 moderation 실행이 안되게 막음

# ========================================================
# 3. 데이터 입력 - 모더레이션 체크 포함 
def read_safe_request(prompt:str) -> str:
    user_request = input(prompt).strip() # 사용자 입력 
    
    if not user_request:
        raise ValueError('입력값이 없습니다. 다시 입력하세요.')

    if is_flagged(user_request):     # 위험한 내용이면 True, 아니면 False 
        print('입력값이 위함한 내용입니다. 다시 입력하세요.')
        raise SystemExit(0) # 프로그램 종료, 0 : 에러없이 종료됨, 1: 에러발생하고 종료됨















