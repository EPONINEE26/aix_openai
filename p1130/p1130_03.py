import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import openai
import time

# import module import add
# import module import *

# module.add()
# module.minus()
# add ()
# minus()

# 냉장고 안에 들어있는 재료를 입력해서 
# 해당되는 요리를 추천받는 프로그램 구혐 

# 1. .env 불러오기 
load_dotenv()
api_key = os.getenv('open_ai_key')
# print(api_key)

# 2. input 입력 -2개 이상 입력하셔야 합니다. 
# 재료를 2개 이상 입력하는 방법 
# message = input('냉장고 속 재료를 쉼표로 구분해서 입력하세요. >> ').strip()
# message = '앙파, 당근'
# m_arr = message.split(',')
# print(len(m_arr))

# message = '앙파, 당근' 
# m_arr = message.split(',')
# if(len(m_arr) <2):
#     print('2개 이상을 입력하셔여 합니다. 구분을 쉽표로 하세요!')
# print(len(m_arr))

# 자바, c인 경우 초기화로 message를 입력하는 것이 좋음

while True:
    message = input('냉장고 속 재료를 쉼표로 구분해서 입력하세요. >> ').strip()
    m_arr = message.split(',')
    if(len(m_arr) <2):
        print('2개 이상을 입력하셔여 합니다. 구분을 쉽표로 하세요!')
    else : break
    
print('입력재료 개수 : ' , len(m_arr))


# 3. open ai client 생성
client = OpenAI(api_key=api_key)

# 4. 시작 시간 체크 
started_at = time.perf_counter() # 현재시간 저장 : 시작시간

# 5. 모델 요청 
try:
    response = client.responses.create(
        model='gpt-5.6',
        instructions=''' 당신은 요리 전문가, 세프입니다.
        [요리이름],[4단계 조리법],[대체 가능한 재료] 로 구분해서 요리를 제안해주세요.
        
        ''' ,
        input = f'사용 가능한 재료 : {message}',
        max_output_tokens=600    
)
except Exception as e:
    print('에러코드 : ', e)

# 6. 종료 시간 체크 
finished_at = time.perf_counter() # 현재시간저장 : 종료시간 

# 7. 검색출력
result = response.output_text.strip()
print('[ 답변 ]') 
print(result)
print('_'*50)
print(f'전체소요시간 : , {started_at-finished_at:.2f}초')

