from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import VoiceProfile, SynthesizedAudio


class UserRegisterForm(UserCreationForm):
    """User registration form with email"""
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add custom CSS classes for styling
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-input'
            field.widget.attrs['placeholder'] = field.label


class VoiceUploadForm(forms.ModelForm):
    """Form for uploading reference audio and transcript"""
    class Meta:
        model = VoiceProfile
        fields = ['name', 'reference_audio', 'reference_transcript']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Voice Profile Name (e.g., "Morgan Freeman Voice")'
            }),
            'reference_audio': forms.FileInput(attrs={
                'class': 'form-input',
                'accept': 'audio/*'
            }),
            'reference_transcript': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Enter the exact transcript of the reference audio...',
                'rows': 4
            })
        }
    
    def clean_reference_audio(self):
        audio = self.cleaned_data.get('reference_audio')
        if audio:
            # Check file size (max 10MB)
            if audio.size > 10 * 1024 * 1024:
                raise forms.ValidationError('Audio file size must be less than 10MB')
        return audio


class TextSynthesisForm(forms.Form):
    """Form for synthesizing text with a cloned voice"""
    voice_profile = forms.ModelChoiceField(
        queryset=VoiceProfile.objects.none(),
        widget=forms.Select(attrs={'class': 'form-input'}),
        label='Select Voice Profile'
    )
    text = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-input',
            'placeholder': 'Enter the text you want to synthesize...',
            'rows': 6
        }),
        label='Text to Synthesize'
    )
    language = forms.ChoiceField(
        choices=[
            ('Auto', 'Auto-detect'),
            ('English', 'English'),
            ('Chinese', 'Chinese'),
            ('Japanese', 'Japanese'),
            ('Korean', 'Korean'),
            ('German', 'German'),
            ('French', 'French'),
            ('Russian', 'Russian'),
            ('Portuguese', 'Portuguese'),
            ('Spanish', 'Spanish'),
            ('Italian', 'Italian'),
        ],
        initial='Auto',
        widget=forms.Select(attrs={'class': 'form-input'}),
        label='Language'
    )
    
    def __init__(self, user=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields['voice_profile'].queryset = VoiceProfile.objects.filter(user=user)
