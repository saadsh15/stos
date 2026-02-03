# VoiceClone - AI Voice Cloning Application

A Django-based web application for voice cloning using the Qwen3-TTS model. Upload reference audio and synthesize speech in any voice with GPU acceleration.

## Features

- � **Voice Cloning**: Clone any voice with just a short audio sample
- � **GPU Accelerated**: Utilizes NVIDIA GPU for fast inference
- � **Web Interface**: Easy-to-use dashboard for managing voices and synthesis
- � **Voice Library**: Save and manage multiple voice profiles
- 📝 **Multi-language**: Support for English, Chinese, and more
- 🔊 **High Quality**: Generate natural-sounding speech with the Qwen3-TTS model

## Prerequisites

- Python 3.11+
- NVIDIA GPU with CUDA support (recommended) or CPU
- 16GB+ RAM (64GB recommended)
- Linux (tested on Fedora/RHEL)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/saadsh15/stos.git
cd stos
```

### 2. Create Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Environment Configuration

```bash
# Copy environment template
cp .env.example .env

# Generate a new SECRET_KEY
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'

# Edit .env and paste the generated SECRET_KEY
```

### 5. Setup Database

```bash
python manage.py migrate
python manage.py createsuperuser  # Create admin account
```

### 5. Create Media Directories

```bash
mkdir -p media/reference_audio media/synthesized_audio
```

## Running the Application

### Development Server

```bash
# Activate virtual environment
source venv/bin/activate

# Run server
python manage.py runserver 0.0.0.0:8000
```

Access the application at `http://localhost:8000`

## Usage

### 1. Register/Login
- Navigate to `http://localhost:8000`
- Create an account or login

### 2. Upload Voice Profile
- Go to Dashboard
- Click "Upload Voice Profile"
- Provide:
  - **Name**: Descriptive name for the voice
  - **Reference Audio**: WAV/MP3 file (10-30 seconds recommended)
  - **Transcript**: Exact text spoken in the audio
- Click "Upload"

### 3. Synthesize Speech
- Select a voice profile from the dashboard
- Enter the text you want to synthesize
- Choose language
- Click "Synthesize"
- Wait for processing (first time takes 10-20 minutes to download models)
- Download the generated audio

### 4. Manage Voices
- View all synthesized audio in the dashboard
- Download or delete previous syntheses
- Delete voice profiles you no longer need

## GPU Support

The application automatically detects and uses your NVIDIA GPU if available.

**Check GPU is being used:**
```bash
# While synthesis is running
nvidia-smi
```

You should see Python process using GPU memory and compute.

## Project Structure

```
stos/
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── voiceclone/           # Main Django project
│   ├── settings.py       # Application settings
│   └── urls.py           # URL routing
├── voices/               # Voice cloning app
│   ├── models.py         # Database models
│   ├── views.py          # View logic
│   ├── forms.py          # Django forms
│   ├── tts_service.py    # TTS model service
│   └── templates/        # HTML templates
├── media/                # Uploaded and generated audio
└── db.sqlite3           # SQLite database
```

## Troubleshooting

### Models Download Slowly
**Issue:** First synthesis takes 10-20 minutes  
**Solution:** This is normal - models are ~4GB and download once. Subsequent runs are instant.

### Out of Memory Error
**Issue:** Application crashes during synthesis  
**Solution:** 
- Close other applications
- Ensure you have 16GB+ free RAM
- GPU mode uses less RAM than CPU mode

### GPU Not Detected
**Issue:** Synthesis runs on CPU (slower)  
**Check:**
```bash
nvidia-smi  # Should show your GPU
python -c "import torch; print(torch.cuda.is_available())"  # Should print True
```

### Port 8000 Already in Use
**Solution:**
```bash
# Use a different port
python manage.py runserver 0.0.0.0:8080
```

## Configuration

### Settings (voiceclone/settings.py)

- **DEBUG**: Set to `False` in production
- **ALLOWED_HOSTS**: Add your domain for production
- **MEDIA_ROOT**: Location for uploaded/generated audio
- **SECRET_KEY**: Change in production

### Environment Variables

```bash
export DEBUG=0  # Production mode
export ALLOWED_HOSTS=yourdomain.com
```

## Performance

### GPU Mode (NVIDIA 4070)
- Model loading: ~10 seconds
- Synthesis (30 words): ~5-10 seconds

### CPU Mode (64GB RAM)
- Model loading: ~30-60 seconds
- Synthesis (30 words): ~1-3 minutes

## License

MIT License - see [LICENSE](LICENSE) file for details

## Credits

- **Qwen3-TTS**: Alibaba Cloud's text-to-speech model
- **Django**: Web framework
- **PyTorch**: Deep learning framework

## Contributing

Pull requests are welcome! For major changes, please open an issue first.

## Support

For issues or questions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Open an issue on GitHub
3. Check Qwen3-TTS documentation

---

**Note:** First synthesis takes 10-20 minutes to download model files (~4GB). This is a one-time process. Subsequent syntheses are much faster.
