"""Voice I/O Engine for JARVIS"""

import logging
from typing import Optional

try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False

try:
    import speech_recognition as sr
    SR_AVAILABLE = True
except ImportError:
    SR_AVAILABLE = False

logger = logging.getLogger(__name__)


class VoiceEngine:
    """Handles speech recognition and text-to-speech"""

    def __init__(self, voice_rate: int = 150, voice_volume: float = 0.9):
        """Initialize Voice Engine"""
        self.voice_rate = voice_rate
        self.voice_volume = voice_volume
        self.engine = None
        self.recognizer = None
        
        self._init_tts()
        self._init_sr()

    def _init_tts(self) -> None:
        """Initialize Text-to-Speech engine"""
        if TTS_AVAILABLE:
            try:
                self.engine = pyttsx3.init()
                self.engine.setProperty('rate', self.voice_rate)
                self.engine.setProperty('volume', self.voice_volume)
                logger.info("Text-to-Speech engine initialized")
            except Exception as e:
                logger.warning(f"TTS initialization failed: {e}")
        else:
            logger.warning("pyttsx3 not available. Install with: pip install pyttsx3")

    def _init_sr(self) -> None:
        """Initialize Speech Recognition"""
        if SR_AVAILABLE:
            try:
                self.recognizer = sr.Recognizer()
                logger.info("Speech Recognition initialized")
            except Exception as e:
                logger.warning(f"SR initialization failed: {e}")
        else:
            logger.warning("speech_recognition not available. Install with: pip install SpeechRecognition")

    def speak(self, text: str) -> None:
        """Convert text to speech"""
        if self.engine:
            try:
                self.engine.say(text)
                self.engine.runAndWait()
                logger.info(f"Spoke: {text[:50]}...")
            except Exception as e:
                logger.error(f"Error speaking: {e}")
                print(f"JARVIS: {text}")
        else:
            print(f"JARVIS: {text}")

    def listen(self, timeout: int = 10) -> str:
        """Listen for voice input"""
        if not self.recognizer:
            logger.warning("Speech Recognition not available")
            return input("Please speak or type your command: ")
        
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = self.recognizer.listen(source, timeout=timeout)
            
            text = self.recognizer.recognize_google(audio)
            logger.info(f"Recognized: {text}")
            return text
            
        except sr.UnknownValueError:
            logger.warning("Could not understand audio")
            return input("I didn't catch that. Please type your command: ")
        except sr.RequestError as e:
            logger.error(f"Speech Recognition error: {e}")
            return input("Error in speech recognition. Please type your command: ")
        except Exception as e:
            logger.error(f"Unexpected error in listen(): {e}")
            return input("Please type your command: ")
