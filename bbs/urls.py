from django.urls import path
from . import views

app_name = 'bbs'

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.thread_create, name='create'),
    path('<int:pk>/', views.detail, name='detail'),
    path('mypage/', views.mypage, name='mypage'),
    path('post/<int:pk>/delete/', views.post_delete, name='post_delete'),
]
