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