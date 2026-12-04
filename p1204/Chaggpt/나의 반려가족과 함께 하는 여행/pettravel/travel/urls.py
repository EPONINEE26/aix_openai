from django.urls import path
from home import views
urlpatterns = [path('', views.index), path('support/', views.support), path('support/notice/', views.notice), path('support/faq/', views.faq), path('support/inquiry/', views.inquiry), path('community/', views.community), path('community/write/', views.bwrite), path('community/view/<int:bno>/', views.bview), path('menu/<str:name>/', views.menu)]
