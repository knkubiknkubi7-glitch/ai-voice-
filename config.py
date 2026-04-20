"""
Configuration file for AI Virtual Assistant
"""

# Assistant Configuration
ASSISTANT_NAME = "Aria"
WAKE_WORD = "hey assistant"

# Speech Recognition Settings
SPEECH_TIMEOUT = 5  # seconds
PHRASE_TIME_LIMIT = 10  # seconds

# Text-to-Speech Settings
TTS_RATE = 175  # words per minute
TTS_VOLUME = 0.9  # 0.0 to 1.0
TTS_VOICE_GENDER = "female"  # "male" or "female"

# API Keys (add your own)
WEATHER_API_KEY = ""  # Get from openweathermap.org
OPENAI_API_KEY = ""  # Get from openai.com
NEWS_API_KEY = ""  # Get from newsapi.org

# Weather Settings
DEFAULT_LOCATION = "New York"
WEATHER_UNITS = "metric"  # "metric" or "imperial"

# Debug Mode
DEBUG = True
VERBOSE_LOGGING = True

# Supported Commands
SUPPORTED_COMMANDS = [
    "greeting",
    "time",
    "date",
    "weather",
    "search",
    "open application",
    "play music",
    "joke",
    "calculator",
    "reminder",
    "news",
    "help",
]
