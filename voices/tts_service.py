import os
import torch
import soundfile as sf
from pathlib import Path
from django.conf import settings


class TTSService:
    """Singleton service for managing Qwen TTS model"""
    _instance = None
    _model = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(TTSService, cls).__new__(cls)
        return cls._instance
    
    def get_model(self):
        """Load and return the TTS model (lazy loading)"""
        if self._model is None:
            try:
                from qwen_tts import Qwen3TTSModel
                
                print("Loading Qwen3-TTS model... This may take a few minutes on first run.")
                self._model = Qwen3TTSModel.from_pretrained(
                    "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
                    device_map="cuda:0" if torch.cuda.is_available() else "cpu",
                    dtype=torch.bfloat16 if torch.cuda.is_available() else torch.float32,
                    attn_implementation="flash_attention_2" if torch.cuda.is_available() else "eager",
                    low_cpu_mem_usage=True,
                )
                print("Model loaded successfully!")
            except Exception as e:
                print(f"Error loading TTS model: {e}")
                raise
        return self._model
    
    def create_voice_clone_prompt(self, ref_audio_path, ref_text):
        """Create a reusable voice clone prompt from reference audio"""
        model = self.get_model()
        
        try:
            prompt_items = model.create_voice_clone_prompt(
                ref_audio=ref_audio_path,
                ref_text=ref_text,
                x_vector_only_mode=False,
            )
            return prompt_items
        except Exception as e:
            print(f"Error creating voice clone prompt: {e}")
            raise
    
    def synthesize_voice(self, text, language, voice_clone_prompt, output_path):
        """Synthesize audio from text using a cloned voice"""
        model = self.get_model()
        
        try:
            # Generate audio
            wavs, sr = model.generate_voice_clone(
                text=text,
                language=language,
                voice_clone_prompt=voice_clone_prompt,
            )
            
            # Save to file
            output_dir = Path(output_path).parent
            output_dir.mkdir(parents=True, exist_ok=True)
            
            sf.write(output_path, wavs[0], sr)
            
            return output_path
        except Exception as e:
            print(f"Error synthesizing voice: {e}")
            raise
    
    def clone_and_synthesize(self, ref_audio_path, ref_text, text, language, output_path):
        """Complete workflow: create prompt and synthesize in one call"""
        try:
            # Create voice clone prompt
            voice_clone_prompt = self.create_voice_clone_prompt(ref_audio_path, ref_text)
            
            # Synthesize audio
            return self.synthesize_voice(text, language, voice_clone_prompt, output_path)
        except Exception as e:
            print(f"Error in clone and synthesize workflow: {e}")
            raise


# Global instance
tts_service = TTSService()
