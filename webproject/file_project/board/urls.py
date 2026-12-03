from django.urls import path,include
from . import views

app_name = 'board'
urlpatterns = [
    path('blist/', views.blist, name='blist'),
    path('bopeni/', views.bopeni, name='bopeni'),
    path('ajax_data/', views.ajax_data, name='ajax_data'),
]