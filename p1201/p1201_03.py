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
#====================================================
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



class LessonPlan(BaseModel):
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
    
    return user_request


# 반복문 
# 올바른 여행지를 입력할 때까지 반복하는 함수
def read_safe_request(prompt: str) -> str:
    # 사용자가 올바른 학년과 수업 주제를 입력할 때까지 계속 반복함
    while True:
        # 1. 학년과 수업 주제 입력받기 (앞뒤 불필요한 공백 제거)
        user_request = input(prompt).strip()

        # 2. 아무것도 안 쓰고 엔터만 쳤을 때
        if not user_request:
            print('입력값이 없습니다. 다시 입력하세요.')
            # 아래 코드는 건너뛰고 맨 위(while True)로 돌아가서 다시 입력받기
            continue

        # 3. 욕설이나 해킹 같은 위험한 단어를 썼을 때 (모더레이션 검사)
        if is_flagged(user_request):
            print('입력값이 위험한 내용입니다. 다시 입력하세요.')
            # 아래 코드는 건너뛰고 맨 위(while True)로 돌아가서 다시 입력받기
            continue

        # 4. 오타나 이상한 단어를 썼는지 사용자가 직접 확인하기 ('여행지' -> '내용'으로 수정)
        print(user_request)
        if input('입력한 내용이 맞으면 1, 다시 입력하려면 2를 누르세요: ').strip() != '1':
            print('잘못 입력하셨습니다. 다시 입력하세요.')
            # 1번이 아니면 맨 위(while True)로 돌아가서 다시 입력받기
            continue

        # 5. 위 조건들을 모두 통과했으므로, 입력받은 값을 돌려주며 반복문과 함수 완전히 끝내기!
        return user_request

# =============================================================================           
# 4. 모델요청 
try : 
    # 모더레이션 검사
    first_request = read_safe_request(
        "첫번째 학년과 수업 주제를 입력하세요 (예 : 3학년, 비누방울 수업) >> "
    )
    # first_request = input('''첫번째 학년과 수업 주제를 입력하세요 (예 : 3학년, 비누방울 수업) >> ''' ) 
    print('첫번째 입력내용 안전검사 : 통과')

except Exception as e:
    print(f'에러코드 : {e}')
    
# ==============================================================================    
    # 캐시 기능 : 검색에서 고정 접두사를 만듬
    # 실제 기업환경에 대한 내용, 정책, 업무지침, 업무메뉴얼 등등 포함해서 넣어놓으면 참고해서 만들어줘... 라고 설정할 수 있음
    # instruction 과 같은 계념이지만, 한번만 지정해 놓으면 그 정의에 의헤 정보를 가져옴
CACHE_POLICY_LINE = (
    "학습 목표와 활동은 직접 연결하고, 학생이 관찰 가능한 행동으로 목표를 작성합니다. "
    "활동은 도입, 탐구, 공유, 정리의 흐름을 따르며 학습자 수준과 수업 시간을 고려합니다. "
    "준비물은 학교에서 쉽게 구할 수 있는 것으로 제한하고 개인정보, 저작권, 신체 안전을 "
    "함께 점검합니다. 교사는 결과를 그대로 사용하지 않고 학급 상황에 맞게 검토합니다."
)

# 1024개 이상의 길이여야 등록이 가능하 
# CACHE_REFERENCE = '\n'.join([f'공통설계기준 : {index:02d}:{CACHE_POLICY_LINE}' for i in range(1,26)])

CACHE_REFERENCE = ""
for index in range(1,26):                     
    CACHE_REFERENCE += f'\n공통설계기준 : {index:02d}:{CACHE_POLICY_LINE}'    

# CACHE_REFERENCE = '\n'.join(
#     f'공통설계기준 : {index:02d}:{CACHE_POLICY_LINE}' for i in range(1,26))

# print(CACHE_REFERENCE)  

DEVELOPER_GUIDE = f''' 
    당신은 학교 수업 설계 전문가입니다.
    반드시 LessonPlan 스키마를 따르고 정확히 두 개의 활동을 작성합니다.
    각 활동은 5분 이상 30분 이하이며, 전체 활동 시간은 가능하면 45분 이내로 구성합니다.
    입력과 관련 없는 정보를 임의로 만들지 말고 교육적으로 안전한 대안을 제시합니다.
    [ 공통 수업 설계 참고 자료 ]
    {CACHE_REFERENCE}
    '''.strip()
    
# 임의로 지정 / 관련 요청들이 캐시 그룹으로 사용됨
CACHE_KEY = 'lesson_planner_v1'  
    
# ==========================================================
# api 에 전달할 입력 데이터 구성 
# 입력 내용 앞에 캐시접두사를 붙여서 입력내용을 생성
def build_cashed_input(user_request:str) -> list[dict[str,object]]:
    ''' 고정 cash정보를 접두사로 붙여서 사용자 input과 함께 전달 '''    
    return [
            {
                'type':'message',
                'role':'developer',
                'content':[
                    {
                        'type':'input_text',
                        'text' : DEVELOPER_GUIDE,
                        # 명시적 지시자로 캐시 접두사를 지정하겠다고 선언
                        'prompt_cache_breakpoint':{'mode':'explicit'},
                    }
                ],
            },
            {
                'type':'message',
                'role':'user',
                'content':[
                    {
                        'type':'input_text',
                        'text':user_request   # 사용자 입력내용 - 모더레이션 완료후
                    }
                ],
            },
        ]


# 모델 요청 ====================================================
def create_lesson_plan(user_request:str):
    ''' 요청을, 구조화 수업안으로 생성 '''
    try : 
        response = client.responses.parse(   # 구조화된 형태로 받으려면 parse 
            model='gpt-5.6',
            input=build_cashed_input(user_request), # 접두사를 붙여 입력내용을 전달
            text_format=LessonPlan,       # LessonPLan 안에 Activity 내용전달 
            prompt_cache_key=CACHE_KEY    # instructions 
        )
                
    except :
        raise RuntimeError('구조화된 수업안을 만들지 못했습니다.')

    plan = response.output_parsed    # LessonPlan 구조에 맞게 리턴됨
    if plan is None:
        raise RuntimeError('구조화된 수업안을 만들지 못했습니다.')
    
    return response,plan      # 리턴 객체와 리턴 내용글을 리턴해 줌 

#==============================================================
# Pydantic 객체를 변수에 맞게 출력
def print_lesson_plan(label:str,plan:LessonPlan)  -> None: # 리턴은 없다는 의미
    print()
    print(f'{label}')
    print(f'수업대상 : {plan.grade}') # grade 변수 출력 
    print(f'수업주제 : {plan.topic}') # grade 변수 출력
    print(f'학습목표 : {plan.objective}') # grade 변수 출력

    for index,activity in enumerate(plan.activities,start=1):  
        print()
        print(f'활동.{index} : {activity.title}') # title 변수 출력 
        print(f'활동시간 : {activity.minutes} 분') # minutes 변수 출력
        print(f'학습목표 : {activity.materials}') # materials  변수 출력

        for step_number, step in enumerate(activity.steps,start=1):
            print()
            print(f'진행.{step_number} : {step}')
                        
        print(f'안전 안내 : {activity.safety_note}')
            
    print()
    print(f'미무리 질문 : {plan.exit_ticket}')

# =============================================================
# 캐시 사용량
def get_cache_metrics(response) -> tuple[int, int]: 
    ''' 응답에서 캐시 읽기와 쓰기 토큰 '''
    input_details = getattr(response.usage, 'input_tokens_details',None)
    if input_details is None:
        return 0,0 
    
    cached_tokens = getattr(input_details,'cached_tokens',0) or 0
    cached_write_tokens = getattr(input_details,'cache_write_tokens',0) or 0
    return cached_tokens,cached_write_tokens

#=================================================================
# 첫번째 요청 결과 
try : 
    # 모델에 요청한 결과를 리턴 받음 
    first_response,first_plan = create_lesson_plan(first_request)
except Exception as e:
    print(f'에러코드 : {e}')
    
# 화면 출력
print_lesson_plan('첫번째 구조와 수업안', first_plan)
first_cached_tokens, first_cache_write_token = get_cache_metrics(first_response)

print()
print('[ 첫번째 요청 캐시 사용량 ]')
print(f'캐시 읽기 토큰 : {first_cached_tokens}')
print(f'캐시 쓰기 토큰 : {first_cache_write_token}')

# =========================================================
# 두 번째 요청 
try: 
    # 모더레이션 검사 
    second_request = read_safe_request('\n두번째 학년과 수업 주제를 입력하세요.>> ')
    print('두번째 입력 안전 검사 : 통과')
    # 모델 요청 
    second_response, second_plan, = create_lesson_plan(second_request)
    
except Exception as e:
    print(f'에러코드 : {e}')
    
print_lesson_plan('두번째 구조와 수업안', second_plan)
second_cached_tokens, second_cache_write_token = get_cache_metrics(second_response)
    
print()
print('[ 두번째 요청 캐시 사용량 ]')
print(f'캐시 읽기 토큰 : {second_cached_tokens}')
print(f'캐시 쓰기 토큰 : {second_cache_write_token}')

# ===========================================================





