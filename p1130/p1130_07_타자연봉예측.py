from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import requests
from bs4 import BeautifulSoup
import time
import os
from dotenv import load_dotenv
from selenium.webdriver.support.ui import Select
from openpyxl import Workbook

# KBO 타자들의 2027년 연봉에 대한
# 예측을 하려고 합니다.
# KBO가면 타자들의 2026년 연봉과
# 타자들의 성적이 있습니다.

# 이것을 가지고 연봉예측 프로그램을 구현해
# 주세요.[오후 2:17]KBO 타자들의 2027년 연봉에 대한
# 예측을 하려고 합니다.
# KBO가면 타자들의 2026년 연봉과
# 타자들의 성적이 있습니다.

# 이것을 가지고 연봉예측 프로그램을 구현해
# 주세요.

# -- 파악을 해보는 시간을 먼저 가지겠습니다.
# 피처에 대한 연봉예측을 했습니다.
# 그런데 이정보도 가공이 된 데이터입니다.


# KBO에서 제공된 정보뿐만 아니고다른 부분도 포함을 해서 데이터를 구축한 것입니다.이를 참고해서타자의 연봉예측을 해보세요.

# url = "https://www.yagoonara.com/players/records"
# options = Options()
# options.add_experimental_option("excludeSwitches", ["enable-automation"])
# options.add_experimental_option("useAutomationExtension", False)
# options.add_argument("--disable-blink-features=AutomationControlled")
# browser = webdriver.Chrome(options=options)
# browser.maximize_window() 
# browser.get(url)
# time.sleep(2)

# url = "https://www.koreabaseball.com/Record/Player/HitterBasic/BasicOld.aspx"
# options = Options()
# options.add_experimental_option("excludeSwitches", ["enable-automation"])
# options.add_experimental_option("useAutomationExtension", False)
# options.add_argument("--disable-blink-features=AutomationControlled")
# browser = webdriver.Chrome(options=options)
# browser.maximize_window() 
# browser.get(url)
# time.sleep(2)

# while True:
#     prev_height = browser.execute_script("return document.body.scrollHeight")
#     print('높이 : ',prev_height)

#     browser.execute_script("window.scrollTo(0,document.body.scrollHeight)")
#     time.sleep(2)

#     next_height = browser.execute_script("return document.body.scrollHeight")
            
#     if prev_height == next_height:
#         break
#     prev_height = next_height


# soup = BeautifulSoup(browser.page_source,'lxml')
# with open('p1130/data/hitter2.html','w',encoding='utf-8') as f:
#     f.write(soup.prettify())
# print('완료')

with open('p1130/data/hitter.html','r',encoding='utf-8') as f:
    soup = BeautifulSoup(f,'lxml')

with open('p1130/data/hitter2.html','r',encoding='utf-8') as f:
    soup = BeautifulSoup(f,'lxml')





