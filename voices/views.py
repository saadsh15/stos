import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from django.http import FileResponse, Http404
from .models import VoiceProfile, SynthesizedAudio
from .forms import UserRegisterForm, VoiceUploadForm, TextSynthesisForm
from .tts_service import tts_service


def index(request):
    """Landing page"""
    return render(request, 'voices/index.html')


def register(request):
    """User registration"""
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome {user.username}! Your account has been created.')
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'voices/register.html', {'form': form})


def user_login(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'voices/login.html')


def user_logout(request):
    """User logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('index')


@login_required
def dashboard(request):
    """User dashboard with voice library and synthesis interface"""
    voice_profiles = VoiceProfile.objects.filter(user=request.user)
    synthesized_audio = SynthesizedAudio.objects.filter(user=request.user)[:10]
    
    upload_form = VoiceUploadForm()
    synthesis_form = TextSynthesisForm(user=request.user)
    
    context = {
        'voice_profiles': voice_profiles,
        'synthesized_audio': synthesized_audio,
        'upload_form': upload_form,
        'synthesis_form': synthesis_form,
    }
    return render(request, 'voices/dashboard.html', context)


@login_required
def upload_voice(request):
    """Handle voice profile upload"""
    if request.method == 'POST':
        form = VoiceUploadForm(request.POST, request.FILES)
        if form.is_valid():
            voice_profile = form.save(commit=False)
            voice_profile.user = request.user
            voice_profile.save()
            messages.success(request, f'Voice profile "{voice_profile.name}" created successfully!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Error creating voice profile. Please check the form.')
    return redirect('dashboard')


@login_required
def synthesize_text(request):
    """Handle text synthesis with cloned voice"""
    if request.method == 'POST':
        form = TextSynthesisForm(user=request.user, data=request.POST)
        if form.is_valid():
            voice_profile = form.cleaned_data['voice_profile']
            text = form.cleaned_data['text']
            language = form.cleaned_data['language']
            
            try:
                # Create output filename
                output_filename = f'synthesized_{voice_profile.id}_{SynthesizedAudio.objects.count() + 1}.wav'
                output_path = os.path.join(settings.MEDIA_ROOT, 'synthesized_audio', output_filename)
                
                # Get reference audio path
                ref_audio_path = voice_profile.reference_audio.path
                ref_text = voice_profile.reference_transcript
                
                # Synthesize audio
                tts_service.clone_and_synthesize(
                    ref_audio_path=ref_audio_path,
                    ref_text=ref_text,
                    text=text,
                    language=language,
                    output_path=output_path
                )
                
                # Save to database
                synthesized = SynthesizedAudio.objects.create(
                    user=request.user,
                    voice_profile=voice_profile,
                    input_text=text,
                    audio_file=f'synthesized_audio/{output_filename}'
                )
                
                messages.success(request, 'Audio synthesized successfully!')
                return redirect('dashboard')
            except Exception as e:
                messages.error(request, f'Error synthesizing audio: {str(e)}')
        else:
            messages.error(request, 'Invalid form data.')
    return redirect('dashboard')


@login_required
def download_audio(request, audio_id):
    """Download synthesized audio file"""
    audio = get_object_or_404(SynthesizedAudio, id=audio_id, user=request.user)
    
    try:
        return FileResponse(
            open(audio.audio_file.path, 'rb'),
            as_attachment=True,
            filename=f'{audio.voice_profile.name}_{audio.id}.wav'
        )
    except FileNotFoundError:
        raise Http404("Audio file not found")


@login_required
def delete_voice_profile(request, profile_id):
    """Delete a voice profile"""
    voice_profile = get_object_or_404(VoiceProfile, id=profile_id, user=request.user)
    voice_profile.delete()
    messages.success(request, f'Voice profile "{voice_profile.name}" deleted successfully.')
    return redirect('dashboard')
