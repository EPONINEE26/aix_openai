import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import openai
import time

# 데이토분석 프로젝트 기획에 따른 단계별 추천을 해주는 프로그램 구현하시오
# 일기예보를 활용한 사업, 상권분석 프로젝트, 주식예축분석,추천프로그램, 건강관리 
# [데이터분석 프로젝트 아이디어],[기획의도],],[4p분석],[실행방안]

load_dotenv()
api_key = os.getenv('open_ai_key')

message = input('데이터분석 프로젝트 주제를 입력하세요. >> ').strip()
# message = input('데이터분석 프로젝트 기획제목을 입력하세요. >> ').strip()
print('입력 검색 : ', message)

client = OpenAI(api_key=api_key)

started_at = time.perf_counter()

try : 
    response = client.responses.create(
        model='gpt-5.6',
    instructions='''당신은 데이터분석 프로젝트 기획 전문가입니다.
    일기예보를 활용한 사업, 상권분석 프로젝트, 주식예측분석,
    추천프로그램, 건강관리 프로그램을 추천해주세요.

    [데이터분석 프로젝트 아이디어]
    [기획의도]
    [4P분석]
    [실행방안]

    위 4가지 항목으로 구분하고 핵심 내용만 간결하게 작성해주세요.
    실행방안은 단계별로 알려주세요.
    ''',

    input=f'데이터분석 : {message}',
    max_output_tokens=600
    )
except Exception as e:
    print('에러코드 : ', e)

finished_at = time.perf_counter()

result = response.output_text.strip()
print('[ 답변 ]') 
print(result)
print('_'*50)
print(f'전체소요시간 : {finished_at-started_at:.2f}초')
# print('전체소요시간 :', round(finished_at-started_at, 2), '초')
print('데이터분석 프로젝트 추천이 완료되었습니다.')
    








