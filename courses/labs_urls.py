from django.urls import path
from . import labs_views as v

urlpatterns = [
    path('', v.lab_list, name='labs'),
    path('reytinq/', v.leaderboard, name='leaderboard'),
    path('<slug:slug>/', v.lab_detail, name='lab'),
]
