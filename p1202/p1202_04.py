import os 
import time
import openai
import base64

from pathlib import Path
from urllib.parse import urlparse
from webbrowser import get
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from openai import OpenAI

# 3. 요리재료 입력 분석 프로그램을 구현하시오
# 요리 추천
# 형태 : 요리 제목, 요리 재료, 요리 시간, 요리 순서
# Pydantic 2개 이상 요리 추천 
# 모더레이션 활용 
# 파일 : openai_홍길동.py, 응답이미지 캡쳐 result.jpg/png - openai_홍길동.zip

# =========================================================
class Activity(BaseModel):
    foodtitle:str = Field(description="요리명")
    foodrecommend:str = Field(description="추천 이유")
    cookingingredients:str = Field(description="재료")
    cookiingorder:str = Field(description="조리 순서")
    minutes:int = Field(ge=30,le=60,description="조리 시간(분)")
    materials:str = Field(description="준비물")
    steps : list[str] = Field(
        min_length=2,
        max_length=4,
        description="순서대로 수행할 2~4개의 요리 단계",
    )
    safety_note : str = Field(description="안전과 개인정보 보호 안내")

class LessonPlan(BaseModel):
    companion:str = Field(description="동행자")
    topic:str = Field(description="주제")
    objectivity:str = Field(description="목표")
    activities:list[Activity] = Field(
        min_length=2,
        max_length=2,
        description="요리 2개"
    )
    exit_ticket:str = Field(description="마무리 질문")

# =============================================
load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

# ================================================
def is_flagged(text: str) -> bool:
    try : 
        moderation = client.moderations.create(
            model='omni-moderation-latest', 
            input = text
        )

    
    except Exception as e:
        print(f'에러코드 : {e}')
        raise RecursionError('모더레이션 체크 실패')
    return moderation.results[0].flagged

# ===================================================
def read_safe_request(prompt:str) -> str:
    user_request = input(prompt).strip()
    
    if not user_request:
        raise ValueError('입력값이 없습니다. 다시 입력하세요.')

    
    if is_flagged(user_request):
        print('입력값이 위험한 내용입니다. 다시 입력하세요.')
        raise SystemExit(0)

    return user_request

# ===================================================
try :
    first_request = read_safe_request(
        '첫번째 요리 동행자, 주제, 재료를 입력하세요. (예: 20대 커플, 한식, 감자, 계란) >> '
    )

    print('첫번째 입력내용 안전검사 : 통과')
except Exception as e:
    print(f'에러코드 : {e}')
    raise SystemExit(0)

# =================================================== 
CACHE_POLICY_LINE = (
    "요리 학습 목표와 활동을 연결하고, 관찰 가능한 행동으로 목표를 작성합니다. "
    "요리 활동은 도입, 탐구, 공유, 정리 순으로 구성하며 학습자 수준과 시간을 고려합니다. "
    "요리 재료와 준비물은 쉽게 구할 수 있는 것으로 제한하고 개인정보, 저작권, 신체 안전을 점검합니다. "
    "요리 전문가는 결과를 학습 상황에 맞게 검토합니다."
)

CACHE_REFERECE = ''

for index in range(1,26):
    CACHE_REFERECE += f'\n공통요리수업설계기준 : {index:02d}:{CACHE_POLICY_LINE}'


DEVELOPER_GUIDE = f'''
    당신은 요리 전문가입니다.
    LessonPlan 스키마에 따라 입력 재료로 요리 2개를 추천합니다.
    각 요리 시간은 30분 이상 60분 이하로 구성합니다.
    입력과 무관한 정보는 제외하고 안전한 대안을 간결하게 제시합니다.
    [ 공통 요리 수업 설계 참고 자료 ]
    {CACHE_REFERECE}
    '''.strip()  
    
CACHE_KEY = 'lesson_planner_v1'
    
# =========================================================
def build_cashed_input(user_request:str) -> list[dict[str,object]]:
    ''' 고정 cash 정보를 접두라로 붙여서 사용자 input과 함께 전달 '''
    return [
        {
            'type' : 'message',
            'role' : 'developer',
            'content' : [
                {
                    'type' : 'input_text',
                    'text' : DEVELOPER_GUIDE,
                    'prompt_cache_breakpoint' : {'mode':'explicit'},
                }
            ],
            
        }, 
        {
            'type' : 'message',
            'role' : 'user',
            'content' : [
                {
                    'type' : 'input_text',
                    'text' : user_request
                }
            ],
        },
    ]

# ==================================================
def create_lesson_plan(user_request:str):
    ''' 요청을, 요리 구조화 수업안으로 생성 '''
    try : 
        response = client.responses.parse(
            model = 'gpt-5.6',
            input = build_cashed_input(user_request),
            text_format = LessonPlan,
            prompt_cache_key=CACHE_KEY            
        )
    except:
        raise RecursionError('요리 구조화된 수업안을 만들지 못했습니다.')

    plan = response.output_parsed
    if plan is None:
        raise RecursionError('요리 구조화된 수업안을 만들지 못했습니다.')

    return response,plan

# ================================================
def print_lesson_plan(label:str,plan:LessonPlan) -> None:
    print()
    print(f'{label}')
    print(f'요리 수업 대상 : {plan.companion} ')
    print(f'요리 수업 주제 : {plan.topic} ')
    print(f'요리 수업 목표 : {plan.objectivity} ')

    for index,activity in enumerate(plan.activities,start=1):
        print()
        print(f'요리 수업 활동.{index} : {activity.foodtitle}')
        print(f'요리 추천 : {activity.foodrecommend}')
        print(f'요리 재료 : {activity.cookingingredients}')
        print(f'요리 순서 : {activity.cookiingorder}')
        print(f'요리 시간 : {activity.minutes}')
        print(f'요리 준비 목록 : {activity.materials}')

        for step_number, step in enumerate(activity.steps,start=1):
            print()
            print(f'요리 진행.{step_number} : {step}')

        print(f'안잔 안내 : {activity.safety_note}')

    print()
    print(f'마무리 질문 : {plan.exit_ticket}')

# =============================================
def get_cache_metricls(response) -> tuple[int, int]:
    ''' 응답에서 캐스 읽기와 쓰기 토큰 '''
    input_details = getattr(response.usage, 'input_tokens_details', None)
    if input_details is None:
        return 0,0 
    
    cached_tokens = getattr(input_details,'cached_tokens',0) or 0
    cached_write_tokens = getattr(input_details,'cache_write_tokens',0) or 0
    return cached_tokens,cached_write_tokens
# ===================================================
try : 
    first_response, first_plan = create_lesson_plan(first_request)    
except Exception as e:
    print(f'에러코드 : {e}')
    
print_lesson_plan('첫번재 요리 구조와 수업안', first_plan)
first_cached_tokens, first_cache_write_token = get_cache_metricls(first_response)

print()
print('[ 첫번째 요청 캐시 사용량 ]')
print(f'캐시 읽기 토큰 : {first_cached_tokens}')
print(f'캐시 쓰기 토큰 : {first_cache_write_token}')

# ====================================================
try : 
    second_request = read_safe_request('\n두번째 요리 수업 학습 동행자와 수업 주제를 입력하세요. >> ')
    print('두번째 입력 안전 검사 : 통과')
    
    second_response, second_plan = create_lesson_plan(second_request)
except Exception as e:
    print(f'에러코드 : {e}')

print_lesson_plan('두번째 요리 구조화 수업안', second_plan)
second_cached_tokens, second_cache_write_token = get_cache_metricls(second_response)
print()
print('[ 두번째 요청 캐시 사용량 ]')
print(f'캐시 읽기 토큰 : {second_cached_tokens}')
print(f'캐시 쓰기 토큰 : {second_cache_write_token}')












