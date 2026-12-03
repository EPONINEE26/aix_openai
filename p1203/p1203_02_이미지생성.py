# 경주에 대한 여행 포스터를 생성하시오
# 파일이름은 직접 입력

import os
import time
from pathlib import Path
from dotenv import load_dotenv
import openai 
from openai import OpenAI

import base64
import binascii
from io import BytesIO
from PIL import Image, UnidentifiedImageError 

LAB_DIR = Path(__file__).resolve().parent
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = Path(__file__).resolve().parent/'outputs'

load_dotenv()
api_key = os.getenv('open_ai_key')
# print(api_key)

client = OpenAI(api_key=api_key)

model = 'gpt-image-2'
image_size = '1536x1024'
EXPECTED_size = (1536,1024)
image_quality = 'medium'
base_image_path = OUTPUT_DIR/'image_Gyeongju.png'
poster_prompt = '''
경주 여행 포스터에 사용할 글자가 없는 가로형 배경 일러스트.
누구가 좋아하고 편안하게 볼 수 있는 색상으로 
깔끔한 평면 벡터와 부드러운 3차원 질감을 결합하고,
위쪽에는 나중에 제목을 넣을 넓고 깨끗한 여백을 남긴다.
오른쪽 아래에는 나중에 새 요소를 추가할 수 있도록 단순한 빈 공간을 남긴다.
글자, 숫자, 학교 로고, 워터마크, 사람 얼굴은 넣지 않는다.
'''.strip()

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
            
def generated_poster() -> Path:
    started_at = time.perf_counter()
    result = client.images.generate(
        model = model,
        prompt = poster_prompt,
        size = image_size,
        quality = image_quality,
        output_format = 'png',       
    )           
            
    image_item = result.data[0] if result.data else None
    image_base64 = getattr(image_item, 'b64_json', None)
    image_bytes = decoded_png(image_base64,EXPECTED_size)

    OUTPUT_DIR.mkdir(parents=True,exist_ok=True)
    base_image_path.write_bytes(image_bytes)
    finished_at = time.perf_counter() - started_at   
    
    return base_image_path

def main() -> None:
    try:
        generated_poster()
    except Exception as e:
        print(f'에러코드 : {e}')

if __name__=='__main__':
    main()


































