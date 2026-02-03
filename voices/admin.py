from django.contrib import admin
from .models import VoiceProfile, SynthesizedAudio


@admin.register(VoiceProfile)
class VoiceProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'created_at']
    list_filter = ['created_at', 'user']
    search_fields = ['name', 'user__username']
    readonly_fields = ['created_at']


@admin.register(SynthesizedAudio)
class SynthesizedAudioAdmin(admin.ModelAdmin):
    list_display = ['voice_profile', 'user', 'created_at']
    list_filter = ['created_at', 'user', 'voice_profile']
    search_fields = ['input_text', 'user__username']
    readonly_fields = ['created_at']
