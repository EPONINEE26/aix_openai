import os
from pathlib import Path
from dotenv import load_dotenv

# .env 파일 불러오기 : 같은 폴더에 있을 경우 
# load_dotenv()

# .env 파일 불러오기 : 다른 폴더에 있을 경우. 민감한 정보가 있는 폴더는 같은 폴더에 만들지 않음 - 디장고에서 구현할 때 이 코드로 진행
# BASE_DIR = Path(__file__) # 현재 폴더 위치 알려줌 
BASE_DIR = Path(__file__).resolve.parent.parent # 상위 폴더 알려줌
# print(BASE_DIR)
load_dotenv(BASE_DIR/'.env')

# open_ai 키 가져옴 
open_ai_key = os.getenv('open_ai_key')
ora_conn = os.getenv('ora_conn')
# print('open_ai_key : ', os.getenv('open_ai_key'))
# print('ora_conn : ', ora_conn)


