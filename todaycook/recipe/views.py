from django.shortcuts import render
import os
import base64
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# 환경변수 파일 경로 설정
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# 환경변수 불러오기
load_dotenv(BASE_DIR / '.env')
api_key = os.getenv('open_ai_key')


# 냉장고 사진 등록 및 이미지 분석
def recommend(request):

    if request.method == 'GET':
        return render(request,'recommend.html')

    else:

        # 등록한 이미지 가져오기
        image = request.FILES.get('image')

        # 이미지 등록 여부 확인
        if not image:
            context = {'error':'냉장고 사진을 등록해주세요.'}
            return render(request,'recommend.html',context)

        try:

            # OpenAI 연결
            client = OpenAI(api_key=api_key)

            # 이미지 데이터 변환
            image_data = base64.b64encode(image.read()).decode('utf-8')

            # 냉장고 이미지 분석
            response = client.responses.create(
                model='gpt-4o-mini',
                input=[
                    {
                        'role':'user',
                        'content':[
                            {
                                'type':'input_text',
                                'text':'사진에서 확인되는 식재료 이름만 한글로 쉼표를 사용하여 출력해줘. 확인되지 않는 식재료는 제외해줘.'
                            },
                            {
                                'type':'input_image',
                                'image_url':f'data:{image.content_type};base64,{image_data}'
                            }
                        ]
                    }
                ]
            )

            # 이미지 분석 결과 저장
            food = response.output_text.strip()

            # 확인된 식재료 출력
            print('확인된 식재료 :',food)

        except Exception as e:

            # 오류 내용 저장
            result = str(e)

            # 오류 내용 출력
            print('이미지 분석 오류 :',result)

            context = {'error':'이미지 분석에 실패했습니다.'}
            return render(request,'recommend.html',context)

        # 분석된 식재료로 요리추천
        return recipe_result(request,food)


# 직접 입력한 식재료로 요리추천
def rlist(request):

    if request.method == 'GET':
        return render(request,'recommend.html')

    else:

        # 입력한 식재료 가져오기
        food = request.POST.get('food','')

        # 입력한 식재료로 요리추천
        return recipe_result(request,food)


# 식재료 비교 및 요리추천
def recipe_result(request,food):

    # 식재료 명칭 통일
    food = food.replace('노란 피망','피망')
    food = food.replace('초록 피망','피망')
    food = food.replace('빨간 피망','피망')
    food = food.replace('빨간 토마토','토마토')
    food = food.replace('꽃양배추','콜리플라워')

    # 식재료 이름 분리
    foods = food.split(',')

    # 기존 JSON 레시피 파일 읽기
    df = pd.read_json('C:/workspace/openai/aix_openai/p1207/data/recipe.json')

    # 추천 요리 저장
    result = []

    # 식재료 일치율 저장
    scores = []

    # 전체 레시피 반복
    for i in range(len(df)):

        # 요리 기본정보 가져오기
        recipe = df['recipe'][i]

        # 인분별 레시피 정보 가져오기
        scales = df['scales'][i]

        # 레시피 정보 존재 여부 확인
        if scales:

            # 첫 번째 인분 기준 선택
            scale = scales[0]

            # 식재료 목록 가져오기
            ingredients = scale['ingredients']

            # 식재료 일치 개수 초기화
            count = 0

            # 보유 식재료 저장
            matched = []

            # 추가 필요 식재료 저장
            missing = []

            # 레시피 식재료 비교
            for item in ingredients:

                # 식재료 이름 가져오기
                name = item['name']

                # 비교용 식재료 명칭 통일
                compare_name = name.replace('노란 피망','피망')
                compare_name = compare_name.replace('초록 피망','피망')
                compare_name = compare_name.replace('빨간 피망','피망')
                compare_name = compare_name.replace('빨간 토마토','토마토')
                compare_name = compare_name.replace('꽃양배추','콜리플라워')

                # 식재료 일치 여부 초기화
                temp = 0

                # 냉장고 식재료와 레시피 식재료 비교
                for f in foods:

                    if compare_name.strip() == f.strip():
                        temp = 1
                        break

                # 일치하는 식재료 저장
                if temp == 1:

                    count = count + 1
                    matched.append(name)

                # 추가로 필요한 식재료 저장
                else:

                    missing.append(name)

            # 일치하는 식재료가 있는 경우
            if count > 0:

                # 전체 필요 식재료 개수
                total = len(ingredients)

                # 식재료 일치율 계산
                score = count / total * 100

                # 추천 요리 정보 저장
                result.append({
                    'recipe':recipe,
                    'scale':scale,
                    'matched':matched,
                    'missing':missing,
                    'count':count,
                    'score':round(score,2)
                })

                # 일치율 저장
                scores.append(score)

    # 최종 추천 요리 저장
    recommend_list = []

    # 일치율이 높은 요리 2가지 선택
    for i in range(2):

        if scores:

            # 가장 높은 일치율 확인
            score = max(scores)

            # 추천 요리 위치 확인
            index = scores.index(score)

            # 일치율이 동일한 요리 비교
            for j in range(len(scores)):

                if scores[j] == score:

                    # 일치 식재료가 많은 요리 우선 선택
                    if result[j]['count'] > result[index]['count']:
                        index = j

            # 최종 추천 요리 저장
            recommend_list.append(result[index])

            # CMD 추천 요리 출력
            print('추천 요리 :',result[index]['recipe']['title'])

            # CMD 일치 식재료 출력
            print('일치 식재료 :',result[index]['matched'])

            # CMD 식재료 일치율 출력
            print('일치율 :',result[index]['score'],'%')

            # 선택한 요리 중복 방지
            result.pop(index)
            scores.pop(index)

    # 추천 결과 전달
    context = {
        'food':food,
        'list':recommend_list
    }

    return render(request,'rlist.html',context)


# 요리 상세보기
def rview(request,rno):

    # 기존 JSON 레시피 파일 읽기
    df = pd.read_json('C:/workspace/openai/aix_openai/p1207/data/recipe.json')

    # 선택한 요리 저장
    result = []

    # 전체 레시피 반복
    for i in range(len(df)):

        # 요리 기본정보 가져오기
        recipe = df['recipe'][i]

        # 인분별 레시피 정보 가져오기
        scales = df['scales'][i]

        # 선택한 요리 번호 확인
        if recipe['idx'] == rno:

            if scales:

                # 선택한 요리 정보 저장
                result.append({
                    'recipe':recipe,
                    'scale':scales[0]
                })

            break

    # 선택한 요리 정보 전달
    context = {'list':result}

    return render(request,'rlist.html',context)