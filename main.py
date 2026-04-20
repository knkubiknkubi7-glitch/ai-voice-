"""
AI Virtual Assistant - Main Application
Similar to Google Assistant, Alexa, or Siri
"""

import sys
from speech_recognition_module import SpeechRecognizer
from nlp_processor import NLPProcessor
from action_executor import ActionExecutor
from response_generator import ResponseGenerator
from text_to_speech import TextToSpeech
import threading
import time

class VirtualAssistant:
    def __init__(self, name="Assistant"):
        self.name = name
        self.running = False
        
        # Initialize modules
        print(f"Initializing {self.name}...")
        self.speech_recognizer = SpeechRecognizer()
        self.nlp_processor = NLPProcessor()
        self.action_executor = ActionExecutor()
        self.response_generator = ResponseGenerator()
        self.tts = TextToSpeech()
        
        print(f"{self.name} initialized successfully!")
    
    def listen(self):
        """Listen for user input via speech recognition"""
        print(f"\n{self.name}: Listening...")
        user_input = self.speech_recognizer.listen()
        
        if user_input:
            print(f"You: {user_input}")
            return user_input
        return None
    
    def process(self, user_input):
        """Process user input through NLP pipeline"""
        # Step 1: Natural Language Processing
        intent_data = self.nlp_processor.process(user_input)
        print(f"Detected Intent: {intent_data['intent']}")
        
        # Step 2: Decision Making & Action Execution
        action_result = self.action_executor.execute(intent_data)
        
        # Step 3: Response Generation
        response = self.response_generator.generate(intent_data, action_result)
        
        return response
    
    def speak(self, response):
        """Convert text response to speech"""
        print(f"{self.name}: {response}")
        self.tts.speak(response)
    
    def run(self):
        """Main loop for the virtual assistant"""
        self.running = True
        
        # Welcome message
        welcome_msg = f"Hello! I'm {self.name}, your AI virtual assistant. How can I help you today?"
        self.speak(welcome_msg)
        
        while self.running:
            try:
                # Listen for user input
                user_input = self.listen()
                
                if user_input:
                    # Check for exit commands
                    if any(word in user_input.lower() for word in ['exit', 'quit', 'goodbye', 'bye']):
                        farewell = "Goodbye! Have a great day!"
                        self.speak(farewell)
                        self.running = False
                        break
                    
                    # Process the input
                    response = self.process(user_input)
                    
                    # Speak the response
                    self.speak(response)
                
                # Small delay to prevent overload
                time.sleep(0.5)
                
            except KeyboardInterrupt:
                print("\n\nShutting down...")
                self.running = False
                break
            except Exception as e:
                print(f"Error: {e}")
                error_response = "Sorry, I encountered an error. Please try again."
                self.speak(error_response)

def main():
    """Entry point for the virtual assistant"""
    print("=" * 50)
    print("AI VIRTUAL ASSISTANT")
    print("=" * 50)
    
    # Create and run the assistant
    assistant = VirtualAssistant(name="Aria")
    assistant.run()

if __name__ == "__main__":
    main()
