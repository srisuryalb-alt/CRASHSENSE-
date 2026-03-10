import os
import speech_recognition as sr
from moviepy import VideoFileClip

class AudioProcessor:
    def __init__(self, upload_dir="uploads"):
        self.upload_dir = upload_dir

    def extract_audio(self, video_path, output_audio_path):
        """
        Extract audio from video file.
        """
        try:
            video = VideoFileClip(video_path)
            audio = video.audio
            audio.write_audiofile(output_audio_path, logger=None)
            video.close()
            return True
        except Exception as e:
            print(f"Error extracting audio: {e}")
            return False

    def speech_to_text(self, audio_path):
        """
        Convert speech in audio file to text using SpeechRecognition.
        """
        recognizer = sr.Recognizer()
        try:
            with sr.AudioFile(audio_path) as source:
                audio_data = recognizer.record(source)
                text = recognizer.recognize_google(audio_data)
                return text
        except sr.UnknownValueError:
            return "Speech not recognized."
        except sr.RequestError as e:
            return f"Error with speech recognition service: {e}"
        except Exception as e:
            return f"Transcription error: {e}"
