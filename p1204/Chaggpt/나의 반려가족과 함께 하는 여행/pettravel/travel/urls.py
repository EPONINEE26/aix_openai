from django.urls import path
from home import views
urlpatterns = [path('', views.index), path('menu/<str:name>/', views.menu)]
