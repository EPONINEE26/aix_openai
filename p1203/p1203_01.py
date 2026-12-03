# open ai 사용
# stream
# 멀티턴
# 파인다이닝, 모더레이션
# 이미지 분석 
# 이미지 생성 - 수정, 추가
# 음석파일 확인 

# 이미지 생성 
import os 
import time
from pathlib import Path
from dotenv import load_dotenv


# 이미지 생성 관련 ==============================
import base64
import binascii 
from io import BytesIO  # 메모리에서 이미지를 체크할 수 있는 라이브러리 / 파일 다운로드
import openai
from openai import OpenAI, OpenAIError
from PIL import Image, UnidentifiedImageError # 이미지 열기, 크기 체크 / 인식오류처리 

# 1. 파일 불러오기
# 파일 저장 위치 확인 
# LAB_DIR = Path(__file__).resolve()
# BASE_DIR = LAB_DIR.parent

LAB_DIR = Path(__file__).resolve().parent # C:\workspace\openai\aix_openai 
BASE_DIR = Path(__file__).resolve().parent

# output 폴더는 없는 상태 - 생성 후 저장 
OUTPUT_DIR = Path(__file__).resolve().parent/'oututs'
# print(LAB_DIR)
load_dotenv()
api_key = os.getenv('open_ai_key')
# print(api_key )

# 2. client 생성 
client = OpenAI(api_key=api_key)

# 3. 모델 속성 생성 
model = 'gpt-image-2'
image_size = '1536x1024'
EXPECTED_SIZE = (1536,1024) # 생성된 이미지 사이즈 확인, 
image_quality = 'medium' # 이미지 생성 품질
base_image_path = OUTPUT_DIR/'image_science.png' # 이미지 저장경로 및 파일 이름 

poster_prompt = ''' 
    중학교 봄 과학 축제 포스터에 사용할 글자가 없는 가로형 배경 일러스트.
    밝은 아이보리 배경, 파란 격자무늬 모서리, 망원경, 행성 모형,
    현미경, 새싹이 자라는 친환경 실험 장치가 조화롭게 배치되어 있다.
    깔끔한 평면 벡터와 부드러운 3차원 질감을 결합하고,
    위쪽에는 나중에 제목을 넣을 넓고 깨끗한 여백을 남긴다.
    오른쪽 아래에는 나중에 새 요소를 추가할 수 있도록 단순한 빈 공간을 남긴다.
    글자, 숫자, 학교 로고, 워터마크, 사람 얼굴은 넣지 않는다.    
'''.strip()

# ==============================================
# Open AI 에서 이미지 전달파일은 Base64 코드 값으로 넘어옴, 실제 png 파일로 변환해야함
def decode_png(image_base64:str|None,expected_size:tuple[int,int]) -> bytes: 
    if not image_base64:
        raise ValueError('이미지가 없습니다. 확인하시기 바랍니다.')
    
    # 에러나도 종료가 되지 않기 위해 try - except 구문을 씀
    # 이미지 변환 
    try:     
        # 파이썬에선 제공하는 b64decode를 사용, png로 변경할 코드를 이 부분이 넣으면 됨
        # decode : base64코드를 이미지로 변환, validate=True : 검증해서 확인
        # 파일로 저장하기 전 단계
        image_bytes = base64.b16decode(image_base64,validate=True)   
    except Exception as e:
        print(f'에러 코드 : {e}')
        
    # 저장한 파일이 진짜 jpg, png, webp로 저장이 되어진 건지 확인하는 과정     
    # 이미지 확인 
    try : 
        with Image.open(BytesIO(image_bytes)) as image:
            image.load()
            if image.format !='PNG':
                raise ValueError('반환된 이미지가 PNG가 형식이 아닙니다.')
            if image_size != expected_size: # 이미지 크기 확인
                raise ValueError(f'반환 이미지 크기가 다릅니다. : {image_size}')        
    except Exception as e:
        print(f'에러 코드 : {e}')
        
    return image_bytes 
    # try 구문이 없을 경우 아래만 작성해도 됨!!!  
    # def decode_png(image_base64:str|None,expected_size:tuple[int,int]) -> bytes: 
    # if not image_base64:
    #     raise ValueError('이미지가 없습니다. 확인하시기 바랍니다.')     
    # return base64.b16decode(image_base64,validate=True) 
        
# ===================================================
# 이미지 생성 해달라고 모델 전달 / 이미지 저장환 위치 전달 
def generate_poster() -> Path: # Path : 파일 저장 위치 
    started_at = time.perf_counter() # 시작시간 
    # response = client.responses.create () : 검색냐용 전달받은 
    result = client.images.generate(         # 이미지 생성 전달받음 
        model = model,
        pormpt = poster_prompt,
        size = image_size,
        quality = image_quality,
        output_format = 'png',        
    )
    
    # result 에서 이미지 코드를 분리 
    image_item = result.data[0] if result.data else None
    # if result.date:
    #     image_item = result.data[0]
    # else : 
    #     image_item =None 
    
    # image_item 에서 base64 코드를 분리
    image_base64 = getattr(image_item,'b64_json',None)
    
    # result 에서 받은 base64 코드값과 (1536,1024)을 보내준다는 의미
    image_bytes = decode_png(image_base64,EXPECTED_SIZE)
        
    # 파일 저장 - 폴더 생성 (mkdir : 폴더 생성) 
    # 폴더 생성 - 상위폴더가 없으면 상위폴더 생성하라는 의미
    # p1203/aaa/outputs/1.jpg로 저장하고 싶을 때 (outputs 의 부모 폴더를 생상해줌, exitst_ok=True 인 경우 폴더가 있으면 에러 내지 말고 그 폴더 내에 저장)
    OUTPUT_DIR.mkdir(parents=True,exist_ok=True)
    base_image_path.write_bytes(image_bytes)   # 파일 저장(outputs/'image_science.png')
    finished_at = time.perf_counter() - started_at
    
    # 출력 화면 
    print(f'생성파일 : {base_image_path.resolve()}')   # resolve : 절대 경로로 저장  
    print(f'이미지 크기 : {image_size}')
    print(f'생성품질 : {image_quality}')
    print(f'소요시간 : {finished_at}')

    return base_image_path # 이미지 저장 위치 리턴해서 전달 (Path)
        
# ==============================================
# 실행 
def main() -> None:
    try :
        generate_poster() # 프로그램 실행 
    except Exception as e:
        print(f'에러 코드 : {e}')  

# 해당파일에서 바로 실행을 하면 main() 함수를 실행         
if __name__ == '__main__':
    main()       
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        