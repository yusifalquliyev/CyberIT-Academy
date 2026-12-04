from django.urls import path
from . import views

urlpatterns = [
    path('otaqlar/', views.room_list, name='rooms'),
    path('otaq/<slug:slug>/', views.room_detail, name='room'),
    path('otaq/<slug:slug>/cavab/<int:qid>/', views.answer, name='room_answer'),
    path('profil/<str:username>/', views.profile, name='profile'),
]
