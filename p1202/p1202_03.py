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


# 2. 육아기록지, 병상기록지, 범죄현장, 부동산계약서 중 원하는 거 선택하여 이미지 분석 프로그램 구현하기 
# 글자부분 출력 
# system_instructions 

# 이미지를 다음 형식으루 분석해주세요
# [ 부동산계약장소 ]
# [ 사진설명 ]
# [ 관련정보 ]
# [ 추가확인 ]

LAB_DIR = Path(__file__).resolve().parent
load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

model = 'gpt-5.6'
allowed_efforts = {'low','medium','high'}
allowed_details = {'auto','low','high','original'}
max_image_bytes = 10*1024*1024 

system_instructions = (
    "당신은 부동산 전문가입니다."    
    "이미지에서 보이지 않는 내용이나 민감한 속상을 추측하지 않습니다."    
)

analysis_prompt = '''"이미지로 보는 부동산 사진 해설을 다음 형식으로 분석해 주세요." [ 부동산 외관 ] - 화면에서 직접 확인되는 대상, 색상, 모양, 위치, 상태만 작성합니다. [ 사진 설명 ] - 관찰 사실에 근거한 해석만 작성하고 확정적인 표현을 피합니다. [ 관련정보 ] - 관찰 사실에 근거한 이미지와 관련된 정보를 작성합니다. [ 추가확인 ] - 더 정확한 판단에 필요한 정보나 촬영 조건을 질문으로 작성합니다. 흐리거나 가려져 확인할 수 없는 내용은 '확인 어려움'이라고 표시해 주세요.'''.strip()

def validate_options(effort:str,detail:str) -> tuple[str,str]:
    normalized_effort = effort.strip().lower()
    normalized_detail = detail.strip().lower()
    
    if normalized_effort not in allowed_efforts:
            raise ValueError("'low','medium','high'중에 선택해 주세요. ")
    if normalized_detail not in allowed_details:
            raise ValueError("'auto','low','high','original' 중에 선택해 주세요. ")

    return normalized_effort, normalized_detail

def analyze_image(image_source:str,effort:str,detail:str) -> tuple[str,float,int]:
    effort,detail = validate_options(effort,detail)
    started_at = time.perf_counter()

    response = client.responses.create (
        model = model,
        reasoning={'effort':effort},
        instructions=system_instructions,
        input = [
            {
                'role' : 'user',
                'content' : [
                    {'type' : 'input_text','text':analysis_prompt},
                    {
                        'type':'input_image',
                        'image_url' : image_source, 
                        'detail':detail,
                    },
                ],
            }         
        ],  
        store=False     
    )

    elapsed = time.perf_counter() - started_at   
    
    if response.status != 'completed':
        details = getattr(response,'incomplete_details',None)
        reason = getattr(details,'reason','모름')
        raise RecursionError(f'응답이 완료되지 않았습니다. : {reason}')

    result_text = response.output_text.strip()
    
    reasoning_tokens = response.usage.output_tokens_details.reasoning_tokens
    return result_text, elapsed, reasoning_tokens

def validate_web_url(image_url:str) -> str:
    cleaned_url = image_url.strip()
    if any(charactor.isspace() for charactor in cleaned_url):
        raise ValueError('URL에는 공백을 포함할 수 없습니다.')
    
    parsed = urlparse(cleaned_url) 
    
    if parsed.scheme not in {'http', 'https'} or not parsed.netloc:
        raise ValueError('http,https로 시작되는 URL 주소를 입력하세요.')

    return cleaned_url

def resolve_local_path(raw_path:str) -> Path:
    cleaned_path = raw_path.strip().strip('"')
    
    candidate = Path(cleaned_path).expanduser()
    if not candidate.is_absolute():
        candidate = LAB_DIR / candidate
    return candidate.resolve()
        
def detect_image_mime(image_bytes):
    if image_bytes.startswith(b"\xff\xd8\xff"):
        # return 'image/jpg'
        return 'image/jpeg'
    if image_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        return 'image/png'
    if (
        len(image_bytes) >=12 
        and image_bytes.startswith(b"RIFF")
        and image_bytes[8:12] == b"WEBP"        
    ):
        return 'image/webp'
    
    raise ValueError ('실제 형식이 jpg,png,webp가 아닙니다. 제대로 된 이미지를 등록해 주세요.')

def to_data_url(image_path:Path) ->str:
    image_size = image_path.stat().st_size
    if image_size == 0:
        raise ValueError('빈 이미지입니다. ')
    if image_size > max_image_bytes:
        raise ValueError('최대 이미지 크기는 10MB입니다.')
    
    image_byte = image_path.read_bytes()
    mime_type = detect_image_mime(image_byte)
    encoded = base64.b64encode(image_byte).decode('ascii')
    
    return f'data:{mime_type};base64,{encoded}'

def main() -> None:
    try:
        mode = input('입력방식ㅇ르 선택하세요. (url/file): ').strip().lower()
        effort = input('추론수정을 선택하세요.(low/medium/high, 기본 medium): ').strip().lower()
        detail = input('세부수준을 선택하세요.(auto/low/high/original, 기본 high): ').strip().lower()
        
        effort = effort or 'medium'
        detail = detail or 'high'
                    
        if mode == 'url':
            image_source = validate_web_url(input('이미지 url입력 : '))            
            
            
        elif mode == 'file':
            image_path = resolve_local_path(input('로컬 이미지 경로입력 : '))
            image_source = to_data_url(image_path)
        else:
            raise ValueError('입력방식은 url 또는 file만 가능합니다.')
        
        result,elapsed,reasoning_tokens = analyze_image(
            image_source = image_source,
            effort = effort,
            detail = detail,
        )
        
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
        
if __name__ == '__main__':
    main()       
        
        
        
        
        
        
        
        
        
        







