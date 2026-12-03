# 분석 없이 경주 여행 포스터 생성하기 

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
from pydantic import BaseModel, Field

LAB_DIR = Path(__file__).resolve().parent
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = Path(__file__).resolve().parent/'outputs'
INPUT_IMAGE_PATH = LAB_DIR / "data" / "Gyungju.jpg"  # 편집할 원본 사진

load_dotenv()
api_key = os.getenv('open_ai_key')

client = OpenAI(api_key=api_key)

# model = 'gpt-image-2'
# image_size = '1536x1024'
# EXPECTED_size = (1536,1024)
# image_quality = 'medium'
# # base_image_path = OUTPUT_DIR/'image_Gyeongju.png'
# base_image_path = OUTPUT_DIR / "image_Gyeongju_direct.png"  # 출력 PNG
# poster_prompt = "원본 사진으로 가로형 여행 포스터 제작. 상단 중앙에 제목 ‘경쥬’만 표시."

model = 'gpt-image-2'
image_size = '1536x1024'
EXPECTED_size = (1536,1024)
image_quality = 'medium'
# base_image_path = OUTPUT_DIR/'image_Gyeongju.png'
base_image_path = OUTPUT_DIR / "image_Gyeongju_direct.png"  # 출력 PNG
# poster_prompt = "원본 사진으로 가로형 여행 포스터 제작. 상단 중앙에 제목 ‘경쥬’만 표시."  # 원본 줄 유지(제목 '경쥬'는 오타로 보임)
poster_prompt = "푸른 하늘과 첨성대, 꽃이 핀 들판을 배경으로 가로형 경주 여행 포스터 제작. 상단 중앙에 제목 ‘경주’만 표시. 야간 풍경과 전통 교량은 제외." # 제목 '경쥬' → '경주' (의도한 표기인지 확인 필요)

# def decoded_png(image_base64:str|None,expected_size:tuple[int,int]) -> int:
def decoded_png(image_base64:str|None,expected_size:tuple[int,int]) -> bytes:  # 반환 타입 표기를 int → bytes 로 변경 (동작에는 영향 없음)
    if not image_base64:
        raise ValueError('빈 이미지 입니다. 확인하시기 바랍니다.')

    try : 
        image_bytes = base64.b64decode(image_base64, validate=True)  
    except Exception as e:
        print(f'에러코드 : {e}')
        raise ValueError(f'이미지 변환 오류 : {e}') # 에러를 출력만 하고 넘어가면 아래에서 image_bytes가 없어 2차 오류가 나므로, 에러를 그대로 다시 던져 원인을 바로 확인

    try : 
        with Image.open(BytesIO(image_bytes)) as image:
            image.load()
            if image.format != 'PNG':
                raise ValueError('반환된 이미지가 PNG 형식이 아닙니다.')
            if image.size != expected_size:
                raise ValueError(f'반환된 이미지 크기가 다릅니다. : {image.size}')
    except Exception as e:
        print(f'에러코드 : {e}')
        raise ValueError(f'이미지 검사 오류 : {e}')
        
    return image_bytes            
            
def generate_poster() -> Path:
    started_at = time.perf_counter()
            
    with open(INPUT_IMAGE_PATH, 'rb') as image_file:
        result = client.images.edit(
            model=model,
            image=image_file,       # 편집할 원본 사진
            prompt=poster_prompt,  # 제목 “경쥬”가 포함된 편집 지시
            size=image_size,
            quality=image_quality,
            output_format="png",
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
        generate_poster() # 프로그램 실행
    except Exception as e:
        print(f'에러코드 : {e}')

# 해당파일에서 바로 실행을 하면 main() 함수를 실행
if __name__ == '__main__':
    main()
    

