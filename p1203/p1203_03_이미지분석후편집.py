# 경주 여행 사진을 입력받아 이미지 활용해서
# 이미지 분석을 해서 이미지를 포함해서 
# 경주 여행 포스터를 생성하기 


# 경주에 대한 여행 포스터를 생성하시오
# 파일이름은 직접 입력

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai 
from openai import OpenAI
from urllib.parse import urlparse 

import base64
import binascii
from io import BytesIO
from PIL import Image, UnidentifiedImageError 
from pydantic import BaseModel, Field

# 기본 분석 사진과 출력 폴더
LAB_DIR = Path(__file__).resolve().parent
BASE_DIR = Path(__file__).resolve().parent
INPUT_IMAGE_PATH = LAB_DIR / "data" / "Gyungju.jpg"
OUTPUT_DIR = Path(__file__).resolve().parent/'outputs'

# 환경 변수 로드 및 API 연결
load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

# 분석에 사용할 모델 이름 (analyze_image에서 사용, 모델명은 확인 필요)
analysis_model = 'gpt-5.6'
#  추론수준 목록
allowed_efforts = {'low','medium','high'}
# 세부수준 목록
allowed_details = {'auto','low','high','original'}
# to_data_url에서 검사하는 최대 이미지 크기 (10*1024*1024 = 10,485,760바이트)
max_image_bytes = 10*1024*1024 
# analyze_image의 instructions에 전달되는 분석 규칙

system_instructions = "여행 사진 분석가입니다. 보이지 않는 내용은 추측하지 않습니다."
# 4개 항목을 3개로 줄이고 항목당 한 문장으로 제한 (분석 결과가 포스터 프롬프트에 들어가므로 짧아야 토큰 절약)

analysis_prompt = '''
사진을 아래 형식으로 분석하세요. 항목당 한 문장.
[장소] 보이는 대상, 색상, 모양만
[설명] 관찰에 근거한 해석
[추가확인] 필요한 정보 질문
확인 불가는 '확인 어려움'
'''.strip()

model = 'gpt-image-2'
image_size = '1536x1024'
EXPECTED_SIZE = (1536,1024)  # 생성된 이미지 사이즈 확인
image_quality = 'medium'     # 이미지 생성 품질
base_image_path = OUTPUT_DIR/'image_science.png'  # 이미지 저장경로 및 파일이름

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
        model=analysis_model,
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
        return "image/jpeg"
        # return 'image/jpg'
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

# main -> analyze_main (아래 main()과 이름이 같으면 덮어써짐), 반환형 str (분석 글을 main()에 전달)
def analyzed_main() -> None:
    try:
        mode = input('입력방식으로 선택하세요. (url/file): ').strip().lower()
        effort = input('추론수정을 선택하세요.(low/medium/high, 기본 medium): ').strip().lower()
        detail = input('세부수준을 선택하세요.(auto/low/high/original, 기본 high): ').strip().lower()
        
        effort = effort or 'medium'
        detail = detail or 'high'
                    
        if mode == 'url':
            image_source = validate_web_url(input('이미지 url입력 : '))            
            
            
        elif mode == 'file':
            image_path = resolve_local_path(input('로컬 이미지 경로입력 : '))
            # data/Gyungju.jpg를 분석 API에 보낼 수 있는 문자열로 변환합니다.
            image_source = to_data_url(INPUT_IMAGE_PATH)
            # image_source = to_data_url(image_path)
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
        
        return result   # [추가] 분석 결과 글을 main()으로 돌려줘서 포스터 프롬프트에 사용
    
    except Exception as e:
        print(f'에러코드 : {e}')
        return ''   # [추가] 실패 시 빈 글 반환 (main()의 result == '' 검사에서 중단)

model = 'gpt-image-2'
image_size = '1536x1024'
EXPECTED_size = (1536,1024)
image_quality = 'medium'
base_image_path = OUTPUT_DIR/'image_Gyeongju.png'


def decoded_png(image_base64:str|None,expected_size:tuple[int,int]) -> int:
    if not image_base64:
        raise ValueError('빈 이미지 입니다. 확인하시기 바랍니다.')

    try : 
        image_bytes = base64.b64decode(image_base64, validate=True)  
    except Exception as e:
        print(f'에러코드 : {e}')

    try : 
        with Image.open(BytesIO(image_bytes)) as image:
            image.load()
            if image.format != 'PNG':
                raise ValueError('반환된 이미지가 PNG 형식이 아닙니다.')
            if image.size != expected_size:
                raise ValueError(f'반환된 이미지 크기가 다릅니다. : {image.size}')
    except Exception as e:
        print(f'에러코드 : {e}')
        
    return image_bytes            
            
# 함수 안의 open(INPUT_IMAGE_PATH, 'rb')는 원본 사진을 열고, 
# prompt=poster_prompt는 main()에서 받은 프롬프트를 편집 요청에 전달
def generated_poster(poster_prompt: str) -> Path:
    started_at = time.perf_counter()  
    
    # 원본 사진을 이용한 이미지 편집 요청
    with open(INPUT_IMAGE_PATH, 'rb') as image_file:
        result = client.images.edit(
            model=model,
            image=image_file,
            prompt=poster_prompt,
            size=image_size,
            quality=image_quality,
            output_format='png'
        )    
    
    image_item = result.data[0] if result.data else None
    image_base64 = getattr(image_item, 'b64_json', None)
    image_bytes = decoded_png(image_base64,EXPECTED_SIZE)   # EXPECTED_size -> EXPECTED_SIZE (중복 선언 제거)

    OUTPUT_DIR.mkdir(parents=True,exist_ok=True)
    base_image_path = OUTPUT_DIR / "image_Gyeongju_analyzed.png"
    base_image_path.write_bytes(image_bytes)   # 이미지를 파일로 실제 저장 (위 대입문 뒤에 있어야 함)
    # base_image_path.write_bytes(image_bytes)'
    # base_image_path = OUTPUT_DIR / "image_Gyeongju_analyzed.png"
    finished_at = time.perf_counter() - started_at   
    
    return base_image_path

def main() -> None:
    try:
        result = analyzed_main()
        if result == '':
            return

        # [수정] "글자가 없는", "글자 넣지 않는다" 삭제 / 위쪽에 제목 글자를 넣도록 지시
        poster_prompt = f'''
{result}
위 분석과 입력 사진을 참고해 경주 여행 포스터용 가로형 일러스트를 만든다.
편안한 색상, 평면 벡터와 부드러운 3D 질감.
위쪽에 '경주 여행' 제목 글자를 크게 넣는다. 오른쪽 아래는 빈 공간.
숫자, 학교 로고, 워터마크, 사람 얼굴은 넣지 않는다.
'''.strip() 
        output_path = generated_poster(poster_prompt)
        print(f"저장 완료: {output_path}") 
    except Exception as e:
        print(f'에러코드 : {e}')
    
if __name__ == "__main__":
    main()