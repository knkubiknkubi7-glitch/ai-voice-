"""
Text-to-Speech Module
Converts text responses to speech
"""

import pyttsx3

class TextToSpeech:
    def __init__(self):
        # Initialize the TTS engine
        self.engine = pyttsx3.init()
        
        # Configure voice properties
        self.configure_voice()
    
    def configure_voice(self):
        """Configure voice properties"""
        # Get available voices
        voices = self.engine.getProperty('voices')
        
        # Set voice (0 for male, 1 for female typically)
        # You can change this to select a different voice
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)  # Female voice
        
        # Set speech rate (words per minute)
        self.engine.setProperty('rate', 175)  # Default is usually 200
        
        # Set volume (0.0 to 1.0)
        self.engine.setProperty('volume', 0.9)
    
    def speak(self, text):
        """
        Convert text to speech
        
        Args:
            text: Text to be spoken
        """
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Error in text-to-speech: {e}")
    
    def change_voice(self, gender='female'):
        """
        Change voice gender
        
        Args:
            gender: 'male' or 'female'
        """
        voices = self.engine.getProperty('voices')
        
        if gender.lower() == 'male' and len(voices) > 0:
            self.engine.setProperty('voice', voices[0].id)
        elif gender.lower() == 'female' and len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)
    
    def set_rate(self, rate):
        """
        Set speech rate
        
        Args:
            rate: Speech rate (words per minute), typically 150-200
        """
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume):
        """
        Set volume
        
        Args:
            volume: Volume level (0.0 to 1.0)
        """
        self.engine.setProperty('volume', volume)
    
    def list_voices(self):
        """List all available voices"""
        voices = self.engine.getProperty('voices')
        for i, voice in enumerate(voices):
            print(f"{i}: {voice.name} - {voice.id}")
