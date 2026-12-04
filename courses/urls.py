from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='courses'),
    path('<slug:slug>/', views.course_detail, name='course_detail'),
    path('<slug:slug>/dars/<int:pk>/', views.lesson_detail, name='lesson'),
    path('<slug:slug>/dars/<int:pk>/tamam/', views.toggle_done, name='toggle_done'),
]
