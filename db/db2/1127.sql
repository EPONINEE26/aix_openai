select * from board;

-- bno 1~10번까지 가져오기
select * from board
where bno>=1 and bno<=10;

select * from board
where bno between 1 and 10;


-- 3,7,11,20,22,23,26,35,36,38,49,54번 삭제
delete board where bno=54;

-- 삭제 후 10개를 불러오면 10개가 아니라 개수가 줄어듬
select * from board
where bno between 1 and 10;

--rownum (삭제 후 번호 재수정)
select rownum, bno, id from board;
select rownum, a.* from board a;

select  rownum, a.* from board a;
select  rownum, a.* from board a
where rownum>=1 and rownum<=10;

-- rownum을 실행하니깐 11번이 1번으로 변경되고 1번이 있었던 정보를 삭제하여 실행하기에 아에 출력이 안됨
select  rownum, a.* from board a
where rownum>=11 and rownum<=20;

select * from board;
select  rownum rnum, a.* from board a;
select * from (select  rownum rnum, a.* from board a)
where rnum>=1 and rnum<=10;
select * from (select  rownum rnum, a.* from board a)
where rnum>=11 and rnum<=20;

select * from board a order by id desc;
select rownum rnum, b.* from (select * from board a order by id desc) b;

select * from 
(select rownum rnum, b.* from (select * from board a order by id desc) b)
where rnum>=1 and rnum<=10;
-- 11번부터 20번 출력 
select * from 
(select rownum rnum, b.* from (select * from board a order by id desc) b)
where rnum>=11 and rnum<=20;

-- 합계점수가 가장 높은 학생 1에서 20을 출력하고 앞에 번호를 부여해서 출력하시오
select * from stuscore;
select name, school, kor,eng,math, kor,eng,math,kor+eng+math as total, avg 
from stuscore order by total desc; 

select rownum rnum, b.* from 
(select a.*,(kor+eng+math) total from stuscore a
order by total desc) b 
where rownum >=1 and rownum<=20;

-- row_number() over():정렬을 먼저 한 후 번호부여
-- rownum : 번호를 먼저 부여한 후 정렬 
select row_number() over (order by kor desc) rnum, a.* 
from stuscore a; 

select * from ( 
select row_number() over (order by kor desc) rnum, a.* 
from stuscore a) 
where rnum >= 1 and rnum <= 20;

select * from ( 
select rownum rnum, b.* from ( 
select a.*, (kor+eng+math) total from stuscore a
order by tot desc ) b
) where rnum>=11 and rnum<=20;

-- rank : 순위
-- rank() : 동일점수가 있을때 중복순위 개수만큼 다음 순위가 증가됨 
-- dense_rank() : 동일점수가 존재해도 다음순위 표시
select * from stuscore;
select rank() over(order by (kor+eng+math) desc), a.* from stuscore a;
select rank() over(order by (kor+eng+math) desc), kor+eng+math from stuscore a;
select dense_rank() over(order by (kor+eng+math) desc), kor+eng+math from stuscore a;

select * from stuscore;
-- add 
alter table stuscore add total number(3);
desc stuscore;
--update 
update stuscore set total = kor+eng+math;
ALTER TABLE stuscore MODIFY total NUMBER(5);

select name,total, rank() over (order by total desc) ranks
from stuscore;

update stuscore set rank=null;
commit;
alter table stuscore modify rank number(5);
desc stuscore;

-- rank() over() 사용해서 rank 컬럼 등수를 입력
select name,total, rank() over (order by total desc) ranks
from stuscore;

--합계점수를 update 사용해서 입력
update stuscore set total = kor+eng+math;
select name,total, rank() over (order by total desc) ranks from stuscore;
select rank() over(order by total desc) ranks from stuscore;
-- 단일 행 하위 질의에 2개 이상의 행이 리턴에러로 안 됨 
--update stuscore set rank = (
--select rank() over(order by total desc) ranks from stuscore
--);

update stuscore set rank = (
select ranks from (
select ranks from (
select name, rank() over(order by total desc) ranks from stuscore
) b 
where a.name=b.name
);

select rank from (
select name, rank() over(order by total desc) ranks from stuscore
) b ;

select name, rank() over(order by total desc) ranks from stuscore;
select ranks from (
select name, rank() over(order by total desc) ranks from stuscore
) b 
where a.name=b.name
);

-- select 
--     a.name, a.total, (
--     select ranks from (
--     select name, rank() over(order by total desc) ranks from stuscore) b 
--     where a.name = b.name
--     ) as ranks from stuscore a;


select no,name,rank from stuscore a;
select no, name,rank() over(order by total desc) ranks from stuscore b;
update stuscore a set rank = (
select ranks from
(select name, rank() over(order by total desc) ranks from stuscore) b 
where a.name=b.name ); 

select * from stuscore order by rank;

create table employees2 as select * from employees;
select * from employees2;

-- employees2 테이블에 rank의 컬럼을 생성하고 
-- 월급이 높은 순으로 rank를 입력하시오
select * from employees2;
select salary, rank() over(order by salary desc) from employees2;
select employee_id, emp_name,salary from employees2 order by salary desc; 
-- rank 컬럼 생성 
alter table employees2 add rank number(5);
desc employees2;
-- primary key가 무엇인지 확인 한 다음 실행을 해야함
select salary, rank() over(order by salary desc) from employees2;
select employee_id, emp_name,salary from employees2 order by salary desc;
select employee_id, emp_name,salary from employees2
where salary=24000;

update employees2 a set rank = (
select ranks from
(select employee_id,emp_name, rank() over(order by salary desc) ranks 
from employees2) b 
where a.employee_id=b.employee_id );

select employee_id, emp_name, salary, rank from employees2;

select * from students;
select * from stuscore;
select * from sturank;

-- member 테이블에 rank 생성하고
-- board bhit가 높은 순으로 순위를 부여해서
-- member 테이블의 rank에 입력하시오
-- board 테이블에 rank 생성하기
select * from member;
select * from board;
alter table member add rank number(5); 
desc member;

select bhit from board;
select a.id, a.name, b.bhit, rank() over(order by b.bhit desc) ranks
from member a, board b
where a.id = b.id;

-- member 테이블에 rank 컬럼에 board 컬럼의 bhit 등수를 입력
update member a set rank = (
select ranks from (
select a.id, rank() over(order by b.bhit desc) ranks 
from member a, board b
where a.id = b.id
) b 
where a.id = b.id and rownum = 1
);
select * from member order by rank asc;

select * from board;
alter table board add rank number(5);
desc board;
select bhit from board;
select id, bhit, rank() over(order by bhit desc) ranks
from board;

-- board 테이블의 rank 컬럼에 등수를 입력
select bhit, rank() over(order by bhit desc) from board;
update board a set rank = (
select ranks from (
select id,rank()over(order by bhit desc) ranks from board
) b
where a.id=b.id
);
select bhit,rank from board order by bhit desc; 

select * from board;
select id, count(bhit)from board;
select id,count(bhit)from board
group by id;

select count(school) from stuscore;
select school,count(school) from stuscore
group by school
order by school desc;

select rownum rnum, a.* from (
select school, count(school) cnt from stuscore  -- cnt : count (school) 의 별칠
group by school
order by cnt desc
) a;

-- 그룹별 등수 출력
-- partition by : 학교(school)별로 칸막이를 나누어 각 학교 안에서만 따로 등수를 매깁니다. (학교가 바뀌면 1등부터 다시 시작합니다.)
select * from stuscore;
select school,total,rank()over(
partition by school
order by total desc) ranks
from stuscore;

-- kor 50점 이상을 출력하시오
select * from stuscore
where kor>=50;

-- eng 80점 이상을 출력하시오
select * from stuscore
where eng>=80;

select * from stuscore;
select * from 
(select * from stuscore where kor>=50) 
where eng>=80;

select * from stuscore;
select bno,a.id,nickname
from board a, member b
where a.id=b.id;

select * from board;
select bno,a.id,nickname,btitle,bcontent,
bgroup,bstep,bindent,bhit
from board a, member b
where a.id=b.id;

select * from board_board;
drop table board;

create table board (
    ebno number(4) primary key,
    id varchar2(100),
    btitle varchar2(1000),
    bcontent clob,
    bgroup number(4),
    bstep number(4) default 0,
    bindent number(4) default 0,
    bhit number(4) default 0,
    bdate date default sysdate,
    bfile varchar2(100)
);

create table member (
    id varchar2(100) primary key,
    pw varchar2(100),
    name varchar2(100),
    nickname varchar2(100),
    tel varchar2(30),
    gender varchar2(10),
    hobby varchar2(100),
    mdate date default sysdate
);

alter table member modify gender varchar2(30);

select * from board;
select * from member;


select * from board_board;
select bno,a.id,nickname,btitle,bcontent,
bgroup,bstep,bindent,bhit
from board a, member b
where a.id=b.id;


select * from board_board;
select bno,a.id,nickname,btitle,bcontent,
bgroup,bstep,bindent,bhit
from board_board a, member_member b
where a.id=b.id;


-- ============================================================================
-- ★ 조인(JOIN)의 큰 분류와 뜻 ★
-- 1. 내부 조인 (INNER / EQUI) : 양쪽 테이블에 연결 조건이 일치하는 데이터만 합치라는 의미!
-- 2. 외부 조인 (OUTER JOIN)   : 한쪽 테이블에 일치하는 데이터가 없어도 누락시키지 말고 살리라는 의미!
-- 3. 비등가 조인 (NON-EQUI)   : 똑같은 값(=)이 아니라 크고 작음이나 범위(BETWEEN) 조건으로 합치라는 의미!
-- 4. 자체 조인 (SELF JOIN)    : 하나의 테이블을 두 개처럼 불러와 자기 자신과 합치라는 의미!
-- 5. 교차 조인 (CROSS JOIN)   : 조건 없이 양쪽 테이블의 모든 행을 1:1로 전부 곱해서 합치라는 의미!
-- ============================================================================


-- ============================================================================
-- [1. EQUI JOIN (등가 조인 - 오라클 내부 조인)]
-- 뜻: 양쪽 테이블에서 id 값이 정확히 일치(=)하는 행만 골라 합치라는 의미!
-- WHERE절 이유: 양쪽에 똑같이 존재하는 id만 연결하기 위해 등호(=)만 사용함
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board a, member_member b
where a.id = b.id;

-- (2) board 와 member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board a, member b
where a.id = b.id;

/* [1번 실행 결과값] 양쪽에 모두 있는 'aaa'만 출력됨 (한쪽에만 있는 'xxx', 'bbb'는 버려짐)
BNO | ID  | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
---------------------------------------------------------------------------
1   | aaa | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
*/


-- ============================================================================
-- [2. INNER JOIN (내부 조인 - 표준 SQL)]
-- 뜻: 1번(EQUI JOIN)과 똑같이 양쪽 테이블에 공통으로 들어있는 id 행만 합치라는 의미!
-- 조건절 이유: 표준 문법 규칙에 따라 콤마(,) 대신 INNER JOIN을 쓰고, 연결 조건을 ON 절에 적음
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board a inner join member_member b
on a.id = b.id;

-- (2) board 와 member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board a inner join member b
on a.id = b.id;

/* [2번 실행 결과값] EQUI JOIN과 동일하게 양쪽에 모두 있는 'aaa'만 출력됨
BNO | ID  | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
---------------------------------------------------------------------------
1   | aaa | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
*/


-- ============================================================================
-- [3. NON-EQUI JOIN (비등가 조인 - 오라클)]
-- 뜻: id 일치 조건 없이, 조회수(bhit)가 0~100 사이인 게시글 행과 회원 테이블의 모든 행을 결합하라는 의미!
-- WHERE절 이유: 등호(=) 대신 범위 연산자(BETWEEN)를 사용하여 조건에 맞는 행들을 결합함
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board a, member_member b
where a.bhit between 0 and 100;

-- (2) board 와 member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board a, member b
where a.bhit between 0 and 100;

/* [3번 실행 결과값] 조회수(bhit)가 0~100 사이인 게시글 행들과 회원 테이블의 모든 행이 결합되어 출력됨
BNO | ID  | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
---------------------------------------------------------------------------
1   | aaa | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
1   | aaa | 이순신   | 제목1  | 내용1    | 1      | 0     | 0       | 10
2   | xxx | 홍길동   | 제목2  | 내용2    | 2      | 0     | 0       | 5
2   | xxx | 이순신   | 제목2  | 내용2    | 2      | 0     | 0       | 5
*/


-- ============================================================================
-- [4. LEFT OUTER JOIN (왼쪽 외부 조인 - 오라클)]
-- 뜻: 왼쪽 게시글은 오른쪽 회원 테이블에 일치하는 id가 없어도 전부 살리고, 없는 칸만 NULL로 채우라는 의미!
-- WHERE절 이유: 회원 테이블에 없는 작성자('xxx') 글이 누락되지 않도록 데이터가 부족한 오른쪽(b.id)에 (+)를 붙임
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board a, member_member b
where a.id = b.id(+);

-- (2) board 와 member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board a, member b
where a.id = b.id(+);

/* [4번 실행 결과값] 왼쪽의 모든 글이 출력되며, 회원 테이블에 없는 'xxx'의 닉네임만 NULL로 출력됨
BNO | ID  | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
---------------------------------------------------------------------------
1   | aaa | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
2   | xxx | NULL     | 제목2  | 내용2    | 2      | 0     | 0       | 5
*/


-- ============================================================================
-- [5. RIGHT OUTER JOIN (오른쪽 외부 조인 - 오라클)]
-- 뜻: 오른쪽 회원은 왼쪽 게시판에 쓴 글이 없어도 전부 살리고, 없는 칸만 NULL로 채우라는 의미!
-- WHERE절 이유: 게시판에 글이 없는 회원('bbb')이 누락되지 않도록 데이터가 부족한 왼쪽(a.id)에 (+)를 붙임
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board a, member_member b
where a.id(+) = b.id;

-- (2) board 와 member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board a, member b
where a.id(+) = b.id;

/* [5번 실행 결과값] 오른쪽의 모든 회원이 출력되며, 글이 없는 회원('bbb')의 게시글 칸은 NULL로 출력됨
BNO  | ID   | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
----------------------------------------------------------------------------
1    | aaa  | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
NULL | NULL | 이순신   | NULL   | NULL     | NULL   | NULL  | NULL    | NULL
*/


-- ============================================================================
-- [6. FULL OUTER JOIN (완전 외부 조인 - 표준 SQL)]
-- 뜻: 왼쪽과 오른쪽 중 한쪽에만 있는 데이터도 버리지 않고 양쪽 모두 살리라는 의미!
-- 조건절 이유: 오라클 (+)는 양쪽 동시 사용이 불가하므로 표준 키워드(FULL OUTER JOIN ~ ON)로 양쪽을 다 살림
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board a full outer join member_member b
on a.id = b.id;

-- (2) board 와 member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board a full outer join member b
on a.id = b.id;

/* [6번 실행 결과값] 글 없는 회원('bbb')과 회원 없는 글('xxx')이 누락되지 않고 전부 출력됨
BNO  | ID   | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
----------------------------------------------------------------------------
1    | aaa  | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
2    | xxx  | NULL     | 제목2  | 내용2    | 2      | 0     | 0       | 5
NULL | NULL | 이순신   | NULL   | NULL     | NULL   | NULL  | NULL    | NULL
*/


-- ============================================================================
-- [7. SELF JOIN (자체 조인 - 오라클)]
-- 뜻: 하나의 테이블에 별칭(a, b)을 두 개 붙여 자기 자신(원글과 답글)과 연결하라는 의미!
-- WHERE절 이유: 같은 테이블을 둘로 불러와 서로 다른 컬럼(bgroup과 bno) 값을 비교해 연결함
-- ============================================================================

-- (1) board_board 테이블 자체 조인
select a.bno, a.id, a.btitle, a.bcontent,
       b.bgroup, b.bstep, b.bindent, b.bhit
from board_board a, board_board b
where a.bgroup = b.bno;

-- (2) board 테이블 자체 조인
select a.bno, a.id, a.btitle, a.bcontent,
       b.bgroup, b.bstep, b.bindent, b.bhit
from board a, board b
where a.bgroup = b.bno;

/* [7번 실행 결과값] 같은 테이블 안에서 그룹번호(bgroup)와 글번호(bno)가 일치하는 행끼리 연결 출력됨
BNO | ID  | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
---------------------------------------------------------------
1   | aaa | 제목1  | 내용1    | 1      | 0     | 0       | 10
2   | xxx | 제목2  | 내용2    | 2      | 0     | 0       | 5
*/


-- ============================================================================
-- [8. CROSS JOIN (교차 조인 / 카테시안 곱 - 오라클)]
-- 뜻: 연결 조건 없이 양쪽 테이블의 모든 행을 1:1로 전부 곱해서 가능한 모든 조합을 만들라는 의미!
-- WHERE절 이유: 공통 연결 컬럼이나 조건이 전혀 없으므로 WHERE 조건절 자체를 생략함
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board a, member_member b;

-- (2) board 와 member 테이블
select bno, a.id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board a, member b;

/* [8번 실행 결과값] 조건 없이 게시판 행 수(2개) × 회원 행 수(2개) = 총 4개의 모든 조합이 출력됨
BNO | ID  | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
---------------------------------------------------------------------------
1   | aaa | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
1   | aaa | 이순신   | 제목1  | 내용1    | 1      | 0     | 0       | 10
2   | xxx | 홍길동   | 제목2  | 내용2    | 2      | 0     | 0       | 5
2   | xxx | 이순신   | 제목2  | 내용2    | 2      | 0     | 0       | 5
*/


-- ============================================================================
-- [9. NATURAL JOIN (자연 조인 - 표준 SQL 내부 조인)]
-- 뜻: 두 테이블에 이름이 똑같은 컬럼(id)이 있을 때, 조건절 없이 자동으로 찾아 등가 조인하라는 의미!
-- 조건절 이유: 같은 이름의 컬럼(id)을 자동으로 연결하므로 조건절을 생략함 (공통 컬럼에 별칭 금지)
-- ============================================================================

-- (1) board_board 와 member_member 테이블
select bno, id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board_board natural join member_member;

-- (2) board 와 member 테이블
select bno, id, nickname, btitle, bcontent,
       bgroup, bstep, bindent, bhit
from board natural join member;

/* [9번 실행 결과값] EQUI JOIN / INNER JOIN과 동일하게 양쪽 모두에 존재하는 'aaa'의 행만 출력됨
BNO | ID  | NICKNAME | BTITLE | BCONTENT | BGROUP | BSTEP | BINDENT | BHIT
---------------------------------------------------------------------------
1   | aaa | 홍길동   | 제목1  | 내용1    | 1      | 0     | 0       | 10
*/


-- ============================================================================
-- [10. JOIN ~ USING (표준 SQL 내부 조인)]
-- 뜻: 두 테이블의 공통 컬럼 중 USING(id) 괄호 안에 지정한 컬럼을 기준으로 내부 조인하라는 의미!
-- 조건절 이유: ON 대신 USING(공통컬럼)을 사용함 (지정된 id 컬럼 앞에 별칭 a., b. 사용 금지)
