from django.urls import path
from . import views

urlpatterns = [
    path('odenis/netice/<str:reference>/', views.result, name='pay_result'),
    path('odenis/bildiris/', views.callback, name='pay_callback'),
    path('odenis/sinaq/<str:reference>/', views.mock, name='pay_mock'),
    path('odenis/<str:plan>/', views.checkout, name='checkout'),
]
