"""
Natural Language Processing Module
Processes user input and extracts intent and entities
"""

import re
from datetime import datetime

class NLPProcessor:
    def __init__(self):
        # Define intent patterns
        self.intent_patterns = {
            'greeting': [
                r'\b(hello|hi|hey|greetings|good morning|good afternoon|good evening)\b',
            ],
            'time': [
                r'\b(what time|current time|time now|what\'s the time)\b',
            ],
            'date': [
                r'\b(what date|today\'s date|current date|what day)\b',
            ],
            'weather': [
                r'\b(weather|temperature|forecast|how\'s the weather|is it raining)\b',
            ],
            'search': [
                r'\b(search for|look up|find|google|tell me about)\b',
            ],
            'open_application': [
                r'\b(open|launch|start)\s+(\w+)',
            ],
            'play_music': [
                r'\b(play|play music|play song)\b',
            ],
            'joke': [
                r'\b(tell me a joke|make me laugh|say something funny|joke)\b',
            ],
            'calculator': [
                r'\b(calculate|what is|what\'s)\s*(\d+\s*[\+\-\*/]\s*\d+)',
            ],
            'reminder': [
                r'\b(remind me|set a reminder|reminder)\b',
            ],
            'news': [
                r'\b(news|headlines|what\'s happening)\b',
            ],
            'help': [
                r'\b(help|what can you do|commands|capabilities)\b',
            ],
            'thank_you': [
                r'\b(thank you|thanks|appreciate it)\b',
            ],
        }
    
    def process(self, text):
        """
        Process text and extract intent and entities
        
        Args:
            text: User input text
            
        Returns:
            Dictionary containing intent, entities, and original text
        """
        text_lower = text.lower()
        
        # Detect intent
        intent = self.detect_intent(text_lower)
        
        # Extract entities
        entities = self.extract_entities(text_lower, intent)
        
        return {
            'intent': intent,
            'entities': entities,
            'original_text': text,
            'processed_text': text_lower
        }
    
    def detect_intent(self, text):
        """
        Detect the intent from user input
        """
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    return intent
        
        # Default intent if no match found
        return 'general_query'
    
    def extract_entities(self, text, intent):
        """
        Extract relevant entities based on intent
        """
        entities = {}
        
        if intent == 'open_application':
            # Extract application name
            match = re.search(r'\b(open|launch|start)\s+(\w+)', text, re.IGNORECASE)
            if match:
                entities['application'] = match.group(2)
        
        elif intent == 'search':
            # Extract search query
            match = re.search(r'\b(search for|look up|find|google|tell me about)\s+(.+)', text, re.IGNORECASE)
            if match:
                entities['query'] = match.group(2)
        
        elif intent == 'calculator':
            # Extract mathematical expression
            match = re.search(r'(\d+\s*[\+\-\*/]\s*\d+)', text)
            if match:
                entities['expression'] = match.group(1)
        
        elif intent == 'play_music':
            # Extract song/artist name
            match = re.search(r'\b(play|play music|play song)\s+(.+)', text, re.IGNORECASE)
            if match:
                entities['music'] = match.group(2)
        
        elif intent == 'weather':
            # Extract location if mentioned
            match = re.search(r'\b(in|at|for)\s+(\w+)', text, re.IGNORECASE)
            if match:
                entities['location'] = match.group(2)
        
        return entities
