from django.urls import path
from . import views

urlpatterns = [
    path('bolmeler/', views.overview, name='sections'),
    path('bolme/<slug:slug>/', views.detail, name='section'),
]
