import json
import pandas as pd

# JSON 파일 읽어오기
df = pd.read_json('C:/workspace/openai/aix_openai/p1207/data/recipe.json')
print(df.head(2))

# 컬럼명 확인
print(df.columns)

# CSV 파일 저장
df.to_csv('C:/workspace/openai/aix_openai/p1207/data/recipe.csv',encoding='utf-8-sig')
print('완료')