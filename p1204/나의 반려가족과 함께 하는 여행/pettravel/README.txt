VS Code에서 pettravel 폴더 열기
터미널: pip install -r requirements.txt
터미널: python manage.py migrate
터미널: python manage.py runserver
브라우저: http://127.0.0.1:8000/
메인 화면 및 관광지 지역 검색 구현. 나머지 메뉴는 이동 가능한 개발 예정 화면이며 실제 로그인, AI, SQL 저장, 교통 API는 미구현.
대표 사진은 기존 AI 디자인 예시이며 관광지 사진은 원본 JSON URL 사용. 인터넷 연결 필요.
고객센터: 상단 메뉴, 메인 바로가기, 하단 링크 연결. 공지사항, FAQ, 문의 등록 및 SQLite 저장 구현. 문의 답변 및 회원 연결은 미구현. 문의 테이블 생성은 migrate 명령 필요.

커뮤니티: 5개 분류, 닉네임·제목·내용 등록, 목록 및 상세 조회 구현. 로그인 연동, 댓글, 사진, 수정·삭제는 개발 예정. 기존 DB 사용 시에도 python manage.py migrate 실행 필요.

실행: pettravel 폴더의 start.bat 실행 (마이그레이션 적용 후 서버 실행). 기존 DB는 삭제하지 않음.
