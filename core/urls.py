from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('premium/', views.premium, name='premium'),
    path('python/', views.playground, name='playground'),
    path('abune/', views.subscribe, name='subscribe'),
    path('robots.txt', views.robots, name='robots'),
    path('gizlilik/', TemplateView.as_view(template_name='legal/privacy.html'), name='privacy'),
    path('qaydalar/', TemplateView.as_view(template_name='legal/terms.html'), name='terms'),
    path('geri-odenis/', TemplateView.as_view(template_name='legal/refund.html'), name='refund'),
    path('elaqe/', TemplateView.as_view(template_name='legal/contact.html'), name='contact'),
]
