from django.urls import path
from . import views

app_name = 'member'

urlpatterns = [
    path('login/',views.login,name='login'),
    path('logout/',views.logout,name='logout'),
    path('membership1/',views.membership1,name='membership1'),
    path('mypage/',views.mypage,name='mypage'),
]