desc board_board;
desc member_member;

alter table board_board add bcontent2 clob;
alter table board_board drop column bcontent2;

CREATE TABLE MEMBER_MEMBER (
    ID NVARCHAR2(30) PRIMARY KEY,
    PW NVARCHAR2(100),
    NAME NVARCHAR2(100),
    NICKNAME NVARCHAR2(100),
    TEL NVARCHAR2(30),
    GENDER NVARCHAR2(10),
    HOBBY NVARCHAR2(100),
    MDATE TIMESTAMP(6)
);

create table board_temp (
    bno number(10),
    id varchar2(100),
    btitle varchar2(1000),
    bcontent varchar2(1000),
    bgroup number(10),
    bstep number(10),
    bindent number(10),
    bhit number(10),
    bdate varchar2(10),
    bfile varchar2(100)
);

select count(*) from board_board;
select * from board_board;
select bno, id, btitle from board_board;
delete from board_board where bno = 1;
commit;

select count(*) from board_temp;
-- drop table board_temp;














