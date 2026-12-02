import os
import time
import openai
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

# 여행 검색
# 여행지를 입력하면
# 여행제목, 여행기간, 교통편, 일정, 이동시간, 식사장소, 여행장소,액티비티 활동 등으로 
# Pydantic Json 형태로 리턴받아 출력하시오 
# 모데레이션도 포함해서 구현하시오 

#======================================================
class Activity(BaseModel):
    title:str = Field(description="여행 제목")
    transport: str = Field(description="교통편 및 이동 시간")
    schedule: str = Field(description="여행 기간 및 일정")
    # period:str = Field(description="여행 기간")
    # travel_time: str = Field(description="이동 시간")
    restaurant:str = Field(description="식사 장소")
    place:str = Field(description="여행 장소")
    minutes:int = Field(ge=30,le=60, description="여행지 액티비티 (분)")    
    materials:str = Field(description="여행 준비 목록")
    steps : list[str] = Field(
        min_length=2,
        max_length=4,
        description="순서대로 진행할 2~4개 여행 활동 단계"
    )
    safety_note:str = Field(description='안전과 개인정보 보호 안내')
    
    
    
    

#======================================================
class LessonPlan(BaseModel):
    # age:str = Field(description="여행 동행 연대")
    companion: str = Field(description="여행 동행자 구성 및 연령대 (예: 30대 부부, 초등학생 자녀 동반 가족)"
    topie:str = Field(description="여행 주제")
    objectivity:str = Field(description="활동 가능한 액티비티 목표")
    activities:list[Activity] = Field(
        min_length=2,
        max_length=2,
        description="정확한 2개의 액티비티 활동"
    )
    exit_ticket:str = Field(description="여행에 대한 마무리 질문")

# =======================================================
load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

def is_flagged(text:str) -> bool:
    try : 
        moderation = client.moderations.create(
            model = 'omni-moderation-latest',
            input = text
        )
    except Exception as e:
        print(f'에러코드 : {e}')
        raise RuntimeError('모더레이션 체크 실패')
    return moderation.results[0].flagged

# =======================================================
# 올바르고 안전한 값을 입력할 때까지 계속 다시 입력받도록 만드는 함수
# 올바른 여행지를 입력받을 때까지 반복하는 함수 만들기
# 여행지 입력받는 함수 시작
def read_safe_request(prompt: str) -> str:
    # 맞다고 할 때까지 계속 반복
    while True:
        # 여행지 입력받기
        user_request = input(prompt).strip()

        # 아무것도 안 썼으면
        if not user_request:
            print('입력값이 없습니다. 다시 입력하세요.')
            # 맨 위로 돌아가서 다시 입력받기
            continue

        # 입력한 여행지 화면에 보여주기
        print(user_request)

        # 맞으면 1번 누르라고 물어보기
        if input('맞으면 1, 다시 입력하려면 2를 누르세요: ').strip() == '1':
            # 1번을 눌렀으니, 입력받은 여행지(user_request)를 최종 결과로 확정하고 끝내기!
            return user_request

# ========================================================
try : 
    first_request = read_safe_request(
        '첫번째 여행지와 여행 목적을 입력하세요. (예: 부산, 힐링여행) >> '
        )
    print('첫번째 입력내용 안전 검사 : 통과')
    
except Exception as e:
    print(f'에러코드 : {e}')
    raise SystemExit(1)
# =========================================================

CACHE_POLICY_LINE = (
    "여행 목표와 활동은 직접 연결하고 여행자가 활동 가능한 행동으로 목표를 작성합니다."
    "엑티비티는 1단계, 2단계, 3단계의 점점 강도의 흐름으로 여행자의 수준과 시간을 고려합니다."
    "여행 준비물은 여행자가 쉽게 구할 수 있는 것으로 제한하고 개인정보, 저작권, 신체안전을"
    "함께 점검합니다. 인솔자는 결과를 그대로 사용하지 않고 여행자의 상황에 맞게 검토합니다."   
)


CACHE_REFERENCE = '\n'.join(
    f'공동설계기준 : {index:02d} : {CACHE_POLICY_LINE}' for index in range(1,26))

DEVELOPER_GUIDE = f'''
    당신은 여행 설계 전문가입니다.
    반드시 LessonPlan 스키마를 따르고 정확히 두 개의 활동을 작성합니다.
    모든 항목은 핵심만 담아 1줄 이내로 아주 간결하게 작성하고, 전체 출력은 800토큰 이내로 맞춥니다.
    각 여행지에서의 액티비티는 30분 이상 60분 이하이며, 전체 액티비티 활동 시간은 가능하면 90분 이내로 구성합니다.
    입력과 관련 없는 정보를 임의로 만들지 말고 안전한 대안을 제시합니다.
    [ 공통 여행 설계 참고 자료 ]
    {CACHE_REFERENCE}
    '''.strip()

CACHE_KEY = 'lesson_planner_v1'

# =====================================================

def build_cashed_input(user_request:str) -> list[dict[str,object]]:
    '''고정 cash정보를 접두사로 붙여서, 사용자 input과 함께 전달'''
    return [
        {
            'type':'message',
            'role':'developer',
            'content':[
                {
                    'type':'input_text',
                    'text' : DEVELOPER_GUIDE,                    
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

# ===========================================================

def create_lessonPlan(user_request:str): 
    ''' 요청을, 구조화 여행 계획안 생성'''
    try : 
        response = client.responses.parse(
            model = 'gpt-5.6',
            input = build_cashed_input(user_request),
            text_format = LessonPlan,
            max_output_tokens=1000,
            prompt_cache_key=CACHE_KEY,
        )
    except Exception as e:
        print(f'에러코드 : {e}')
        raise SystemExit(1)

    plan = response.output_parsed
    if plan is None:
        raise RuntimeError('구조화된 여행 계획안을 만들지 못했습니다.')

    return response, plan
    
# =================================================================
def print_lesson_plan(label:str,plan:LessonPlan) -> None:
    print()
    print(f'{label}')
    # print(f'여행동행 대상 : {plan.age}') 
    print(f"여행동행 대상 : {plan.companion}")
    print(f'여행주제 : {plan.topic}')
    print(f'여행목표 : {plan.objectivity}')

    for index, activity in enumerate(plan.activities,start=1):
        print()
        print(f'여행제목.{index} : {activity.title}')
        # print(f'여행기간 : {activity.period}')
        print(f"교통편 : {activity.transport}")
        print(f'여행일정 : {activity.schedule}')
        # print(f'이동시간 : {activity.travel_time}') 
        print(f'식사장소 : {activity.restaurant}')
        print(f'여행장소 : {activity.place}')
        print(f'액티비티 : {activity.minutes}')
        print(f'여행 준비 목록 : {activity.materials}')
        
        for step_number, step in enumerate(activity.steps,start=1):
            print()
            print(f'진행.{step_number} : {step}')
        
        print(f'안전 안내 : {activity.safety_note}')

    print()
    print(f'마무리 질문 : {plan.exit_ticket}')

# ===========================================================
def get_cache_metrics(response) -> tuple[int,int]:
    ''' 응답에서 캐시 읽기와 쓰기 토큰 '''
    input_details = getattr(response.usage,'input_tokens_details',None)
    if input_details is None:
        return 0,0
        
    cached_tokens = getattr(input_details,'cached_tokens', 0) or 0
    cached_write_tokens = getattr(input_details,'cache_write_tokens',0) or 0
    return cached_tokens, cached_write_tokens
    
# ===========================================================
try : 
    first_response,first_plan = create_lessonPlan(first_request)
except Exception as e:
    print(f'에러코드 : {e}')
    raise SystemExit(1)

print_lesson_plan('첫번째 구조화 여행 계획안', first_plan)
first_cached_tokens, first_cached_write_tokens = get_cache_metrics(first_response)

print()
print('[ 첫번째 요청 캐시 사용량 ]')
print(f'캐시 읽기 토큰 : {first_cached_tokens}')
print(f'캐시 쓰기 토근 : {first_cached_write_tokens}')

# ============================================================
try : 
    second_request = read_safe_request('\n두번째 여행지와 여행주제를 입력하세요.>> ')
    print('두번째 입력 안전 검사 : 통과')
    
    second_response, second_plan = create_lessonPlan(second_request)
    
except Exception as e:
    print(f'에러코드 : {e}')
    raise SystemExit(1)

print_lesson_plan('두번째 여행 계획안', second_plan)
second_cached_tokens, second_cached_write_tokens = get_cache_metrics(second_response)

print()
print('[ 두번째 요청 캐시 사용량 ]')
print(f'캐시 읽기 토큰 : {second_cached_tokens}')
print(f'캐시 쓰기 토근 : {second_cached_write_tokens}')



