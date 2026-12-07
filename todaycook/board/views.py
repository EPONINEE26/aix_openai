from django.shortcuts import render, redirect
from board.models import Board
from member.models import Member
from django.db.models import F


# 사용후기 목록
def blist(request):

    qs = Board.objects.all().order_by('-bno')

    context = {'list':qs}

    return render(request,'blist.html',context)


# 사용후기 상세보기
def bview(request,bno):

    # 조회수 증가
    Board.objects.filter(bno=bno).update(
        bhit=F('bhit')+1
    )

    qs = Board.objects.get(bno=bno)

    context = {'board':qs}

    return render(request,'bview.html',context)


# 사용후기 등록
def bwrite(request):

    # 로그인 여부 확인
    if not request.session.get('session_id'):
        return redirect('/member/login/')

    if request.method == 'GET':

        return render(request,'bwrite.html')

    else:

        btitle = request.POST.get('btitle')
        bcontent = request.POST.get('bcontent')
        bfile = request.FILES.get('bfile')

        member = Member.objects.get(
            id=request.session['session_id']
        )

        Board.objects.create(
            btitle=btitle,
            bcontent=bcontent,
            bfile=bfile,
            member=member
        )

        return redirect('/board/blist/')


# 사용후기 수정
def bupdate(request,bno):

    qs = Board.objects.get(bno=bno)

    # 작성자 여부 확인
    if request.session.get('session_id') != qs.member.id:

        return redirect('/board/blist/')

    if request.method == 'GET':

        context = {'board':qs}

        return render(request,'bupdate.html',context)

    else:

        qs.btitle = request.POST.get('btitle')
        qs.bcontent = request.POST.get('bcontent')

        bfile = request.FILES.get('bfile')

        if bfile:

            qs.bfile = bfile

        qs.save()

        return redirect('/board/blist/')


# 사용후기 삭제
def bdelete(request,bno):

    qs = Board.objects.get(bno=bno)

    # 작성자 및 요청방식 확인
    if request.session.get('session_id') == qs.member.id:

        if request.method == 'POST':

            qs.delete()

    return redirect('/board/blist/')