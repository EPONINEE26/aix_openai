from django.urls import path, include
from . import views

app_name = 'board'
urlpatterns = [
    path('blist/', views.blist, name='blist'),
    path('bview/', views.bview, name='bview'),
    path('bsave/', views.bsave, name='bsave'),

]