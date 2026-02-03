from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload-voice/', views.upload_voice, name='upload_voice'),
    path('synthesize/', views.synthesize_text, name='synthesize_text'),
    path('download/<int:audio_id>/', views.download_audio, name='download_audio'),
    path('delete-profile/<int:profile_id>/', views.delete_voice_profile, name='delete_voice_profile'),
]
