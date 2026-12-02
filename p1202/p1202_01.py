import os 
import time 
from pathlib import Path
from webbrowser import get
from dotenv import load_dotenv

import openai
from openai import OpenAI
from pydantic import BaseModel, Field

import base64
from urllib.parse import urlparse

# 이미지 분석 - 이미지를 업로드해서 어떤 이미지인지 분석하는 프로그램 구현 

# 1. 파일 불러오기
LAB_DIR = Path(__file__).resolve().parent

load_dotenv() 
api_key = os.getenv("OPEN_AI_KEY") 
# print(api_key)

# 2. client 생성
client = OpenAI(api_key=api_key)

# =====================================================
# 3. 설정
MODEL = "gpt-5.6"  
allowed_efforts = ["low","medium","high"]  # 이미지 품질
allowed_styles = ["auto","low","high","original"]  # 이미지 분석난이도 
max_image_bytes= 10*1024*1024 # 업로드 이미지 크기 10mb 이하 이미지를 업로드 하라는 의미

systems_instructions = (
    "당신은 중고등학교 과학 관찰 활동을 돕는 조교입니다. "
    "이미지에서 보이지 않는 내용이나 사람의 신원, 감정, 건강 상태 같은 "
    "민감한 속성을 추측하지 않습니다."
)

analysis_prompt = ''' 
    [관찰 사실]
    화면에서 직접 확인되는 대상, 색상, 모양, 위치, 상태만 작성합니다.
    [가능한 해석]
    관찰 사실에 근거한 해석만 작성하고 확정적인 표현을 피합니다.
    [추가 확인]
    더 정확한 판단에 필요한 정보나 촬영 조건을 질문으로 작성합니다.
    흐리거나 가려져 확인할 수 없는 내용은 ‘확인 어려움’이라고 표시해 주세요.
'''.strip()

# =======================================
# 사용자 입력 체크 
def validate_options(effort:str, detail:str) -> tuple[str,str]:
    normalized_effort = effort.strip().lower() # 'low', 'medium', 'high' 로 지정을 했기에 소문자로 변경해야함. 대문자가 입력되면 모두 소문자로 변경함
    normalized_detail = detail.strip().lower()
    
    if normalized_effort not in allowed_efforts:
        raise ValueError("'low', 'medium', 'high' 중 하나를 입력하세요. ")
    if normalized_detail not in allowed_styles:  
        raise ValueError("'auto','low','high','original' 중 하나를 입력하세요. ")
    return normalized_effort, normalized_detail

# =======================================
# api응답 추론 토큰 사용량 체크 
def extract_reasoning_tokens(response:object) -> int:              # int, str : 정확도가 올라가기에 작성하는 것이 좋음
    usage = getattr(response, "usage", None)                       # api 전체 토큰 사용량 
    output_details = getattr(usage, "output_tokens_details", None) # 출력에 사용된 토큰 정보 
    return getattr(output_details, "reasoning_tokens", 0) or 0     # 추론에 사용된 토큰 정보

# =======================================
# open ai 이미지 분석 전달 
def analyze_image(image_source:str, effort:str, detail:str) -> tuple[str,float,int]:  
    effort, detail = validate_options(effort, detail)  # 사용자 입력 정보 체크
    started_at = time.perf_counter()  # 시작 시간 
    
    
    # 모델 정보 전달
    response = client.responses.create(
        model=MODEL,  
        reasoning={"effort": effort},  # 추론 난이도 - 정밀하게 추론할지 
        instructions = systems_instructions,  # 시스템 지시사항 전달
        # instructions=f"{systems_instructions}\n{analysis_prompt}\n분석 난이도: {detail}, 이미지 품질: {effort}",
        input=[
            {
                'role': 'user',
                'content': [
                    {'type': 'input_text', 'text': analysis_prompt},
                    {
                        'type': 'input_image',  # 지금 보내는 데이터는 이미지입니다"라고 알리는 고정된 글자
                        #  (따옴표 없음): 코드를 짜는 사람이 각자 원하는 값을 넣는 자리(변수)이므로 따옴표를 뺌
                        'image_url': image_source, # 실제로 보낼 이미지 데이터(주소 또는 파일)가 들어가는 자리. 
                        'detail': detail, # 지금부터 이미지 화질 설정값을 알려주겠다"라고 항목 이름을 표시하는 고정된 글자
                    },
                ]
            }
        ],
        # 실습이미지에 대한 응답을 서버측 대화상태로 보관하지 앟ㄴ음 
        store = False    
        )

# 종료시간 - 시작시간
    elapsed = time.perf_counter() - started_at

    # 정상종료가 되지 않았으면 에러처리
    if response.status != 'completed':
        details = getattr(response,'incomplete_details',None)
        reason = getattr(details,'reason','모름')
        raise RuntimeError(f'응답이 완료되지 않았습니다.:{reason}')

    # 정상적인 결과
    result_text = response.output_text.strip()

    # 추론에 사용된 토큰 수
    reasoning_tokens = extract_reasoning_tokens(response)
    return result_text,elapsed,reasoning_tokens   # 추론결과,경과시간,토큰수
        
# ===========================================
# 입력 정보 : 입력된 url 체크 
def validate_web_url(image_url:str) -> str:
    cleaned_url = image_url.strip()    # 공백제거
    if any(charactor.isspace() for charactor in cleaned_url): # 공백확인
        raise ValueError('URL에는 공백을 포함할 수 없습니다.')

    parsed = urlparse(cleaned_url)  # urlparse : url 파싱하는 함수

    if parsed.scheme not in {'http','https'} or not parsed.netloc:
        raise ValueError('http,https로 시작하는 URL주소를 입력하세요.')

    return cleaned_url

# ==========================================
# 입력정보 : 로컬이미지 경로 체크 
def resolve_local_path(raw_path:str) -> Path: # 리턴 타입이 Path 
    cleaned_path = raw_path.strip().strip("") # 경로를 절대경로로 변환
    
    candidate = Path(cleaned_path).expanduser()            # expanduser() : 실제 경로로 변환, ~를 홈디렉토리로 변환
    # candidate = Path(cleaned_path).expanduser().resolve()  # resolve() : 절대경로로 변환
    
    if not candidate.is_absolute():
        candidate = LAB_DIR / candidate  # 상대경로를 절대경로로 변환
    return candidate.resolve()  # 절대경로로 변환

# ==========================================
# 이미지 분석을 합니다. 파일을 업로드 하세요.... 파일 선택 
# url / file url
# url 경로를 입력하세요. 
# file 경로를 입력하세요.
# 이미지 품질 난이도를 선택하세요
# 이미지 분석 난이도를 선택하세요 
# 분석결과
# ============================================
# 이미지 업로드 
# 이미지 파일 형식 체크  
def detect_image_mime(image_bytes):
    # 파일 확장자가 제대로 되어 있는지 확인 (jpg,png,webp 만 가능 )   
    if image_bytes.startswith(b"\xff\xd8\xff"):        # 이미지 앞부분 체크, jpg : (b"\xff\xd8\xff"). byte 코드 시작. jpg 이미지다라는 의미
        return 'image/jpg'      
    if image_bytes.startswith(b"\x89PNG\r\n\x1a\n"):   # png : (b"\x89PNG\r\n\x1a\n"). byte 코드 시작. png 이미지다라는 의미   
        return 'image/png'   
    if (
        len(image_bytes) >=12
        and image_bytes.startwith(b'RIFF')
        and image_bytes[8:12] == b"WEBP"     
    ): 
        return 'image/webp'

    raise ValueError('실제  형식이 jpg,png,webp가 아닙니다. 제대로 된 이미지를 등록해 주세요.')


# ====================================================
# Base64 파일변환 / open ai로 전달할 data변환해야 함.
def to_data_url(image_path:Path) -> str:
    image_size = image_path.stat().st_size   # 파일용량확인
    if image_size == 0:
        raise ValueError('빈 이미지 입니다.')
    if image_size > max_image_bytes:         # 10MB
        raise ValueError('최대 이미지 크기는 10MB입니다.')

    # 이미지 파일 바이너리 데이터 읽음
    image_byte = image_path.read_bytes()
    # 이미지 형식이 맞는지 확인 - jpg,png,webp
    mime_type = detect_image_mime(image_byte)
    # base64 인코딩
    encoded = base64.b64encode(image_byte).decode('ascii')

    # data:image/png;base64,didfaldfiejldfladfadf....이런 식으로 출력
    # data: 글자, {mime_type} 변수 값, ;base64, 글자, {encoded} 변수 값을 순서대로 이어 붙여 하나의 문자열로 만든 뒤 반환하라는 코드
    return f'data:{mime_type};base64,{encoded}'

# ===============================================
# 프로그램 시작
def main() -> None:
    try:
        mode = input('입력방식을 선택하세요.(url/file): ').strip().lower()
        effort = input(
            '추론수정을 선택하세요.(low/medium/high, 기본 medium): ').strip().lower()
        detail = input(
            '세부수준을 선택하세요.(auto/low/high/original, 기본 high): ').strip().lower()
        effort = effort or 'medium'
        detail = detail or 'high'

        # 이미지 링크 입력 / url 또는 file
        if mode == 'url':
            # http,https인지 확인, location 포함되어 있는지 확인
            image_source = validate_web_url(input('이미지 url입력 : '))
        elif mode == 'file':
            # 상대경로이면 절대경로로 변경, jpg,png,webp인지 체크
            image_path = resolve_local_path(input('로컬 이미지 경로입력 : '))
            # base64 변경
            image_source = to_data_url(image_path)
        else:
            raise ValueError('입력방식은 url 또는 file 만 가능합니다.')

        # 모델 전달 - openai 데이터 전달 / 분석결과,경과시간,사용토큰수
        # 함수이름 : 변수이름 이기에 따옴표가 없음
        result,elapsed,reasoning_tokens = analyze_image(
            image_source = image_source,
            effort = effort,
            detail = detail,
        )
        
        # 출력부분 
        print()
        print('[ 분석결과 ]')
        print(result)
        print('[ 추론수준 ]')
        print(effort)
        print('[ 이미지 세부수준 ]')
        print(detail)
        print('[ 소요시간 ]')
        print(f'{elapsed:.2f} 초')
        print('[ 추론토큰 ]')
        print(reasoning_tokens)

    except Exception as e:
        print(f'에러코드 : {e}')

# 현재파일에서 시작하면 처음으로 main() 함수를 바로 시작
# 실행한 위치의 이름이 __main__이면 main() 실행함
if __name__=='__main__':
    main()














