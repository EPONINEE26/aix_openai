"""
URL configuration for todaycook project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # 관리자 페이지 연결
    path('admin/',admin.site.urls),

    # 메인페이지 연결
    path('',include('home.urls')),

    # 사용후기 연결
    path('board/',include('board.urls')),

    # 회원관리 연결
    path('member/',include('member.urls')),

    # 상품관리 연결
    path('product/',include('product.urls')),

    # 요리추천 연결
    path('recipe/',include('recipe.urls')),

]

# 이미지 파일 연결
urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)