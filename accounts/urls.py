from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', views.SafeLoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('kabinet/', views.dashboard, name='dashboard'),

    path('parol-berpa/', auth_views.PasswordResetView.as_view(
        template_name='accounts/pr_form.html',
        email_template_name='accounts/pr_email.txt',
        subject_template_name='accounts/pr_subject.txt',
        success_url=reverse_lazy('password_reset_done')
    ), name='password_reset'),

    path('parol-berpa/gonderildi/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='accounts/pr_done.html'
         ), name='password_reset_done'),

    path('parol-berpa/tamam/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='accounts/pr_complete.html'
         ), name='password_reset_complete'),

    path('parol-berpa/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='accounts/pr_confirm.html',
             success_url=reverse_lazy('password_reset_complete')
         ), name='password_reset_confirm'),
]
