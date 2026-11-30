import os
import time
import openai
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# 실시간 긴급의료조치에 대해서 설명해줘 

load_dotenv()
api_key = os.getenv('open_ai_key')

ingredints = input('의료에 대해 질문하세요. >> ').strip()

client = OpenAI(api_key=api_key)

first_delta_at = None


# 실시간 사용 변수 지정 
pieces = []
completed_response = None

# 모델 지정 
try : 
    stream = client.responses.create(
        model='gpt-5.6',
        instructions=(''' 당신은 의료전문가입니다. 
        증상을 가지고 긴급의료조치를 설명해주세요. 
        [1단게],[2단계],[3단계],[4단계] 순으로 단계별로 설명해주세요.     
        '''
        ),     
        input = f'긴급의료조치 단계별 : {ingredints}',
        stream=True
    )
    
    # response 에 대한 반복실행
    for event in stream:
        if event.type == "response.output_text.delta":
            pieces.append(event.delta)
            print(event.delta,end='',flush=True)
            completed_response = event.response
        elif event.type == 'response.completed':
            completed_response = event.response  

except Exception as e: 
    print(f'에러 코드 : , {e}')
    
finished_at = time.perf_counter()

print()
full_text = ''.join(pieces)

print()
print(f'수집한 전체 글자개수 : {len(full_text)} 개')
print('-'*40)
print(completed_response)

