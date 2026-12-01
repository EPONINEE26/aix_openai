import os
import time
import openai
from dotenv import load_dotenv
from openai import OpenAI

# 멀티턴
# 여행지를 입력하면 경주에 부모님이랑 여행을 할거야. 
# 부산에서 출발해서 경주 1박 2일 여행코스를 추천해줘
# 2박3일 여행코스로 변경해줘

load_dotenv()
api_key = os.getenv('open_ai_key')
# print(api_key)

client = OpenAI(api_key=api_key)

ASSISTANTS_INSTRUCTIONS = '''당신은 여행 전문가입니다. 여행지를 입력하면 1박2일 코스를 알려주세요.
반드시 전체 답변을 500자 이내로 아주 간결하게 작성하세요.
서론과 결론은 생략하고, 아래 6개 항목만 각각 1줄씩 핵심만 적어주세요.

[여행지]
[여행지소개] (1문장 요약)
[이동시간] (주요 코스 간 이동시간만)
[식사추천] (메뉴 및 식당 1~2곳)
[디저트추천] (카페 및 디저트 1곳)
[부모님과 함께하는 액티비티] (1가지 추천)
'''

def create_turn(user_input:str,previous_id:str | None):
    request_options : dict = {
        'model' : 'gpt-5.6',
        'instructions' : ASSISTANTS_INSTRUCTIONS,
        'input' : user_input,
        'max_output_tokens' : 600
    }
    
    if previous_id is not None:
        request_options['previous_response.id'] = previous_id
        
    try : 
        response = client.responses.create(**request_options)  
        # response = client.responses.create(**request_options,stream=True)        
    except Exception as e:
        print(f'에러코드 : ', {e})
    
    if not response.output_text.strip():
        raise RuntimeError('응답이 없습니다. 모델이 응답하지 않았습니다.')
    
    return response 


ingredients = input('여행지를 입력하세요. (경주) >> ')

started_time = time.perf_counter()
first_delta_at = None 

pieces:list[str] = []
completed_response = None
# completed_response2 = None

first_response = create_turn(ingredients,previous_id = None)

print()
print('[ 첫번째 응답 ]')
print(first_response.output_text)
print(f'첫번째 response_id : {first_response.id}')

for event in first_response:
    if event.type =='response.output_text.delta':
        if first_delta_at is None:
            first_delta_at = time.perf_counter() # 첫번째 응답이 온 시간
        pieces.append(event.delta)           # 부분적인정보를 리스트에 저장
        print(event.delta,end='',flush=True) # 바로 출력
    elif event.type == 'response.completed':
        completed_response = event.response  # 완료정보를 저장
        print(f'첫번째 response_id : {completed_response.id}')
        

print()
follow_up = input('추가 질문을 입력하세요. (일정 변경 또는 장소 변경) >> ')
second_response = create_turn(follow_up,previous_id=completed_response.id)

print()
for event in second_response:
    if event.type == 'response.output_text.delta':
        pieces.append(event.delta)
        print(event.delta,end='',flush=True)
    elif event.type == 'response.completed':
        completed_response2 = event.response
        print(f'두번째 response_id : {completed_response2.id}')

finished_time = time.perf_counter()

all_text = ''.join(pieces)
print('전체 글자수 : ', len(all_text))
print('첫번째 id : ', completed_response.id)
print('두번째 id : ', completed_response2.id)
print('첫번째 응답까지 걸린 시간 : ', first_delta_at-started_time)
print('첫번째 응답까지 걸린 시간 : ', first_delta_at-started_time)
print('실행시간 : ', finished_time-started_time)




