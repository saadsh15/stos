from django.db import models
from django.contrib.auth.models import User


class VoiceProfile(models.Model):
    """Stores user's voice cloning profiles with reference audio"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='voice_profiles')
    name = models.CharField(max_length=100)
    reference_audio = models.FileField(upload_to='reference_audio/')
    reference_transcript = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.user.username}"


class SynthesizedAudio(models.Model):
    """Stores generated audio files"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='synthesized_audio')
    voice_profile = models.ForeignKey(VoiceProfile, on_delete=models.CASCADE, related_name='synthesized_audio')
    input_text = models.TextField()
    audio_file = models.FileField(upload_to='synthesized_audio/')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.voice_profile.name} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
