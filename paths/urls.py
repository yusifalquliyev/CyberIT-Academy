from django.urls import path
from . import views

urlpatterns = [
    path('yollar/', views.path_list, name='paths'),
    path('yol/<slug:slug>/', views.path_detail, name='path'),
]
