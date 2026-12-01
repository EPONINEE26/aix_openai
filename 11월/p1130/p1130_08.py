import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import openai
import time


# 유투브 : 이번달 역사스토리 최고 조회수
# 영상 10개 리스트를 알려줘.
# chat gpt api 이용 파이썬 프로그램으로만들어줘

# 유튜브 : 이번 달 역사 스토리 최고 조회수
# 영상 10개 리스트를 알려줘.
# ChatGPT API 이용 파이썬 프로그램

# 유튜브 : 이번 달 역사 스토리 최고 조회수
# 영상 10개 리스트를 알려줘.
# ChatGPT API 이용 파이썬 프로그램

load_dotenv()
api_key = os.getenv('open_ai_key')

# 유튜브 영상 검색 요청 내용
message = '''
유튜브에서 이번 달 역사 스토리 영상 중
조회수가 가장 높은 영상 10개를 알려줘.

순위, 영상 제목, 채널명, 업로드 날짜,
조회수, 유튜브 영상 링크를 출력해줘.

조회수가 높은 순서대로 정렬하고
확인되지 않은 정보는 임의로 생성하지 마.
'''

# OpenAI API 연결
client = OpenAI(api_key=api_key)

# 시작 시간 저장
started_at = time.perf_counter()

# 결과 저장 변수 초기화
result = ''

# ChatGPT API 요청 및 오류 처리
try:
    response = client.responses.create(
        model='gpt-5.6',
        input=message
    )

    # API 응답 결과 저장
    result = response.output_text.strip()

# 오류 발생 시 오류 내용 저장
except Exception as e:
    result = str(e)

# 검색 결과 존재 여부 확인
if result == '':
    result = '검색 결과가 없습니다.'

else:
    result = result.strip()

# 종료 시간 저장
finished_at = time.perf_counter()

# 유튜브 영상 검색 결과 출력
print('[ 이번 달 유튜브 역사 스토리 TOP 10 ]')
print(result)
print('_'*50)
print(f'전체소요시간 : {finished_at-started_at:.2f}초')
print('유튜브 역사 스토리 영상 검색 처리가 완료되었습니다.')