import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import openai
import time

# chat gpt유투브 : 이번달 역사스토리 최고 조회수영상 10개 리스트를 알려줘.
# chat gpt api 이용 파이썬 프로그램으로만들어줘

import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import openai
import time

# 환경변수 불러오기
load_dotenv()
api_key = os.getenv('open_ai_key')

# 검색 요청 내용
message = '이번 달 유튜브 역사 스토리 영상 중 조회수가 가장 높은 영상 10개를 알려줘.'

# OpenAI API 연결
client = OpenAI(api_key=api_key)

# 프로그램 시작 시간
started_at = time.perf_counter()

# 결과 저장 변수
result = ''

try:
    # ChatGPT API에 검색 내용 전달
    response = client.responses.create(
        model='gpt-4o-mini',
        instructions='영상 제목, 채널명, 조회수, 게시일, 유튜브 주소를 조회수 내림차순으로 정리해줘. 확인되지 않은 정보는 작성하지 말고, 실시간 조회가 불가능하면 데이터없음이라고 출력해줘.',
        input=message
    )

    # 응답 결과 저장 및 앞뒤 공백 제거
    result = response.output_text.strip()

# API 연결 오류 처리
except Exception as e:
    result = str(e)

# 프로그램 종료 시간
finished_at = time.perf_counter()

# 검색 결과 확인
if result == '':
    result = '데이터없음'
else:
    result = result.strip()

# 최종 결과 출력
print('[ 이번 달 유튜브 역사 스토리 TOP 10 ]')
print(result)
print('_'*50)
print(f'전체소요시간 : {finished_at-started_at:.2f}초')
print('유튜브 역사 스토리 영상 검색 요청이 종료되었습니다.')







