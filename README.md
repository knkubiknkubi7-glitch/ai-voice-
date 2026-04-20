# AI Virtual Assistant

A voice-controlled AI virtual assistant similar to Google Assistant, Amazon Alexa, or Siri.

## Features

🎤 **Speech Recognition** - Converts your voice to text using Google Speech Recognition  
🧠 **Natural Language Processing** - Understands your intent and extracts relevant information  
⚡ **Action Execution** - Performs tasks based on your commands  
💬 **Response Generation** - Creates natural, conversational responses  
🔊 **Text-to-Speech** - Speaks responses back to you  

## Capabilities

The assistant can:
- ⏰ Tell you the current time and date
- 🔍 Search the web for information
- 📱 Open applications (Calculator, Notepad, Browser, etc.)
- 🎵 Play music on YouTube
- 😄 Tell jokes
- 🧮 Perform calculations
- 📰 Show latest news
- ☁️ Check weather (requires API key)
- And much more!

## Architecture

```
┌─────────────────────────────────────────────────┐
│                  User Input                      │
│                   (Voice)                        │
└────────────────────┬────────────────────────────┘
                     │
        ┌────────────▼────────────┐
        │  Speech Recognition     │
        │   (speech_recognition)  │
        └────────────┬────────────┘
                     │
                     │ Text
                     │
        ┌────────────▼────────────┐
        │   NLP Processor         │
        │  (Intent Detection)     │
        └────────────┬────────────┘
                     │
                     │ Intent + Entities
                     │
        ┌────────────▼────────────┐
        │   Action Executor       │
        │  (Decision Making)      │
        └────────────┬────────────┘
                     │
                     │ Action Result
                     │
        ┌────────────▼────────────┐
        │  Response Generator     │
        │   (NLG)                 │
        └────────────┬────────────┘
                     │
                     │ Text Response
                     │
        ┌────────────▼────────────┐
        │  Text-to-Speech (TTS)   │
        │      (pyttsx3)          │
        └────────────┬────────────┘
                     │
        ┌────────────▼────────────┐
        │      Audio Output        │
        └─────────────────────────┘
```

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install PyAudio (Required for microphone access)

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

Or download the wheel file from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

## Usage

### Run the assistant:

```bash
python main.py
```

### Example Commands:

- "What time is it?"
- "What's the date today?"
- "Search for Python programming"
- "Open calculator"
- "Play some music"
- "Tell me a joke"
- "What is 25 plus 17?"
- "Show me the news"
- "Help" - to see all capabilities

### Exit commands:
- "Exit"
- "Quit"
- "Goodbye"
- "Bye"

Or press `Ctrl+C`

## Project Structure

```
ai-virtual-assistant/
│
├── main.py                          # Main application entry point
├── speech_recognition_module.py     # Speech-to-text conversion
├── nlp_processor.py                 # Natural language processing
├── action_executor.py               # Action execution and decision making
├── response_generator.py            # Natural language response generation
├── text_to_speech.py                # Text-to-speech conversion
├── config.py                        # Configuration settings
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## Configuration

Edit `config.py` to customize:
- Assistant name
- Speech recognition settings
- TTS voice and speed
- API keys for external services
- Default locations and preferences

## Adding API Integrations

### Weather API:
1. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
2. Add the key to `config.py`
3. Implement the API call in `action_executor.py`

### News API:
1. Get a free API key from [NewsAPI](https://newsapi.org/)
2. Add the key to `config.py`
3. Implement the API call in `action_executor.py`

### OpenAI GPT Integration:
1. Get an API key from [OpenAI](https://openai.com/)
2. Install: `pip install openai`
3. Add AI-powered responses for complex queries

## Extending Functionality

### Adding New Intent:

1. **Add pattern to `nlp_processor.py`:**
```python
'new_intent': [
    r'\b(trigger|words|pattern)\b',
]
```

2. **Add handler in `action_executor.py`:**
```python
def handle_new_intent(self, entities):
    # Your action logic
    return {'success': True, 'data': result}
```

3. **Add response generator in `response_generator.py`:**
```python
def generate_new_intent_response(self, result):
    return f"Response message: {result['data']}"
```

## Troubleshooting

### Microphone not working:
- Check microphone permissions
- Test with: `python -m speech_recognition`
- Ensure PyAudio is properly installed

### TTS not working:
- Windows: Make sure SAPI5 is available
- macOS: Uses nsss by default
- Linux: Install espeak: `sudo apt-get install espeak`

### Recognition timing out:
- Adjust `SPEECH_TIMEOUT` in config.py
- Speak closer to the microphone
- Check for background noise

## Advanced Features (Future Enhancements)

- 🔐 Wake word detection (always listening mode)
- 🌐 Multi-language support
- 🤖 Integration with GPT/LLMs for advanced conversations
- 📊 Context awareness and conversation history
- 🏠 Smart home device control
- 📧 Email and calendar integration
- 🎯 Personalized responses based on user preferences
- 💾 Database for reminders and tasks

## Requirements

- Python 3.7+
- Working microphone
- Internet connection (for speech recognition)
- Speakers or audio output

## License

This project is open source and available for educational purposes.

## Credits

Built with:
- SpeechRecognition - for voice input
- pyttsx3 - for voice output
- Python standard library

---

**Note:** This is a basic implementation. For production use, consider adding:
- Error handling and logging
- Database for persistent storage
- Advanced NLP with spaCy or transformers
- Cloud deployment capabilities
- Security and privacy features
