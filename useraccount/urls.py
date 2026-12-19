from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views

urlpatterns = [
    path('', views.login_view, name='login_view'),
    path('register/', views.register, name='register'),
    path('logout/', LogoutView.as_view(next_page='login_view'), name='logout'),
    path('student/', views.student, name='student'),
    path('teacher/', views.teacher, name='teacher'),
    path('headdep/', views.headdep, name='headdep'),
    path('users/', views.UserAPIView.as_view(), name='users'),
    path('users/<int:pk>/', views.UserRetrieveAPIView.as_view(), name='user'),
]
