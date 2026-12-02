# 숫자를 입력해서 합계를 계산하는 프로그램을 구현하시오

# while True:
#     try:
#         num1 = int(input("숫자를 입력하세요>> "))
#         num2 = int(input("숫자를 입력하세요>> "))
#         print(f"합계 : {num1 + num2}")
#         # break
#     # except ValueError:
#     #     print("숫자를 입력하지 않았습니다. 다시 입력하세요.")
#     # except Exception as e:
#     #     print(f"에러 코드 {e}")
        
#     except Exception as e:
#         print(f"숫자만 입력 가능합니다. {e}")    
        
            
# =======================================        
        
# while True:
#     try:
#         a = input("숫자를 입력하세요>> ")
#         b = input("숫자를 입력하세요>> ")

#         if not a.isdigit() or not b.isdigit():
#             print("숫자를 입력하지 않았습니다. 다시 입력하세요.")
#             continue  # 아래 코드를 실행하지 않고 다시 처음부터 입력받음

#         num1 = int(a)
#         num2 = int(b)
#         print(f"합계 : {num1 + num2}")
#         break

#     except Exception as e:
#         print(f"에러 코드 {e}")    


while True:
    num1 = input('첫번째 숫자를 입력하세요.>> ')
    if num1.isdigit():
        num1 = int(num1)
    else:
        print('숫자만 입력 가능합니다.')
        continue

    num2 = input('두번째 숫자를 입력하세요.>> ')
    if num2.isdigit():
        num2 = int(num2)
    else:
        print('숫자만 입력 가능합니다.')
        continue
    print(f'합계 : {num1+num2}')
    
