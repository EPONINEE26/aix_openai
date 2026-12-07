from django.urls import path
from . import views

app_name = 'recipe'

urlpatterns = [
    path('recommend/',views.recommend,name='recommend'),
    path('rlist/',views.rlist,name='rlist'),
    path('rview/<int:rno>/',views.rview,name='rview'),
]