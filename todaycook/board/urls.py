from django.urls import path
from board import views

app_name = 'board'

urlpatterns = [

    path('blist/',views.blist,name='blist'),
    path('bview/<int:bno>/',views.bview,name='bview'),
    path('bwrite/',views.bwrite,name='bwrite'),
    path('bupdate/<int:bno>/',views.bupdate,name='bupdate'),
    path('bdelete/<int:bno>/',views.bdelete,name='bdelete'),

]