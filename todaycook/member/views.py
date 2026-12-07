from django.shortcuts import render, redirect
from member.models import Member


# 로그인
def login(request):

    # 로그인 페이지 연결
    if request.method == 'GET':
        return render(request,'login.html')

    # 로그인 정보 전달
    else:
        id = request.POST.get('id')
        pw = request.POST.get('pw')

        # 회원정보 검색
        qs = Member.objects.filter(id=id,pw=pw)

        # 로그인 성공 및 세션 저장
        if qs:
            request.session['session_id'] = qs[0].id
            request.session['session_nickname'] = qs[0].nickname
            temp = 1

        # 로그인 실패
        else:
            temp = 0

        context = {'temp':temp}
        return render(request,'login.html',context)


# 로그아웃
def logout(request):

    # 세션 정보 삭제
    request.session.clear()

    context = {'temp':2}
    return render(request,'login.html',context)


# 회원가입
def membership1(request):

    # 회원가입 페이지 연결
    if request.method == 'GET':
        return render(request,'membership1.html')

    # 회원가입 정보 전달
    else:
        id = request.POST.get('id')
        pw = request.POST.get('pw')
        nickname = request.POST.get('nickname')

        # 아이디 중복 검색
        qs = Member.objects.filter(id=id)

        # 아이디 중복
        if qs:
            temp = 0

        # 신규 회원정보 저장
        else:
            Member.objects.create(
                id=id,
                pw=pw,
                nickname=nickname
            )

            temp = 1

        context = {'temp':temp}
        return render(request,'membership1.html',context)


# 마이페이지
def mypage(request):

    # 로그인 여부 확인
    if not request.session.get('session_id'):
        return redirect('/member/login/')

    # 로그인 회원정보 검색
    qs = Member.objects.get(id=request.session['session_id'])

    context = {'member':qs}
    return render(request,'mypage.html',context)