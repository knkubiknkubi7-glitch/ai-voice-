"""
Action Executor Module
Executes actions based on detected intent
"""

import os
import webbrowser
from datetime import datetime
import subprocess
import platform
import random

class ActionExecutor:
    def __init__(self):
        self.system = platform.system()
    
    def execute(self, intent_data):
        """
        Execute action based on intent
        
        Args:
            intent_data: Dictionary containing intent and entities
            
        Returns:
            Dictionary containing action result
        """
        intent = intent_data['intent']
        entities = intent_data['entities']
        
        # Route to appropriate action handler
        action_handlers = {
            'greeting': self.handle_greeting,
            'time': self.handle_time,
            'date': self.handle_date,
            'weather': self.handle_weather,
            'search': self.handle_search,
            'open_application': self.handle_open_application,
            'play_music': self.handle_play_music,
            'joke': self.handle_joke,
            'calculator': self.handle_calculator,
            'reminder': self.handle_reminder,
            'news': self.handle_news,
            'help': self.handle_help,
            'thank_you': self.handle_thank_you,
            'general_query': self.handle_general_query,
        }
        
        handler = action_handlers.get(intent, self.handle_general_query)
        result = handler(entities)
        
        return result
    
    def handle_greeting(self, entities):
        """Handle greeting intent"""
        greetings = [
            "Hello! How can I assist you?",
            "Hi there! What can I do for you?",
            "Hey! I'm here to help!",
            "Greetings! How may I help you today?"
        ]
        return {'success': True, 'message': random.choice(greetings)}
    
    def handle_time(self, entities):
        """Handle time query"""
        current_time = datetime.now().strftime("%I:%M %p")
        return {'success': True, 'time': current_time}
    
    def handle_date(self, entities):
        """Handle date query"""
        current_date = datetime.now().strftime("%B %d, %Y")
        day_of_week = datetime.now().strftime("%A")
        return {'success': True, 'date': current_date, 'day': day_of_week}
    
    def handle_weather(self, entities):
        """Handle weather query"""
        location = entities.get('location', 'your location')
        # In a real implementation, you would call a weather API
        return {
            'success': True, 
            'location': location,
            'note': 'Weather API integration needed'
        }
    
    def handle_search(self, entities):
        """Handle search query"""
        query = entities.get('query', '')
        if query:
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            return {'success': True, 'query': query, 'action': 'opened browser'}
        return {'success': False, 'message': 'No search query provided'}
    
    def handle_open_application(self, entities):
        """Handle opening applications"""
        app_name = entities.get('application', '').lower()
        
        # Common applications mapping
        apps = {
            'notepad': 'notepad.exe',
            'calculator': 'calc.exe',
            'chrome': 'chrome.exe',
            'firefox': 'firefox.exe',
            'explorer': 'explorer.exe',
            'paint': 'mspaint.exe',
            'browser': 'chrome.exe',
        }
        
        if app_name in apps:
            try:
                if self.system == 'Windows':
                    os.startfile(apps[app_name])
                elif self.system == 'Darwin':  # macOS
                    subprocess.call(['open', '-a', app_name])
                else:  # Linux
                    subprocess.call([app_name])
                return {'success': True, 'application': app_name}
            except Exception as e:
                return {'success': False, 'error': str(e)}
        
        return {'success': False, 'message': f'Application {app_name} not found'}
    
    def handle_play_music(self, entities):
        """Handle music playback"""
        music = entities.get('music', 'music')
        # Open YouTube or Spotify
        search_url = f"https://www.youtube.com/results?search_query={music.replace(' ', '+')}"
        webbrowser.open(search_url)
        return {'success': True, 'music': music}
    
    def handle_joke(self, entities):
        """Tell a joke"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the programmer quit his job? Because he didn't get arrays!",
            "What do you call a bear with no teeth? A gummy bear!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "What do you call a fake noodle? An impasta!",
        ]
        return {'success': True, 'joke': random.choice(jokes)}
    
    def handle_calculator(self, entities):
        """Handle calculations"""
        expression = entities.get('expression', '')
        try:
            # Safe evaluation of mathematical expressions
            result = eval(expression, {"__builtins__": {}}, {})
            return {'success': True, 'expression': expression, 'result': result}
        except:
            return {'success': False, 'message': 'Invalid calculation'}
    
    def handle_reminder(self, entities):
        """Handle reminders"""
        return {
            'success': True, 
            'message': 'Reminder feature needs implementation with a database or notification system'
        }
    
    def handle_news(self, entities):
        """Handle news requests"""
        # Open news website
        webbrowser.open("https://news.google.com")
        return {'success': True, 'action': 'opened news'}
    
    def handle_help(self, entities):
        """Provide help information"""
        capabilities = [
            "Tell you the time and date",
            "Search the web",
            "Open applications",
            "Play music on YouTube",
            "Tell jokes",
            "Perform calculations",
            "Check the news",
            "And much more!"
        ]
        return {'success': True, 'capabilities': capabilities}
    
    def handle_thank_you(self, entities):
        """Respond to thanks"""
        responses = [
            "You're welcome!",
            "Happy to help!",
            "Anytime!",
            "My pleasure!"
        ]
        return {'success': True, 'message': random.choice(responses)}
    
    def handle_general_query(self, entities):
        """Handle general queries"""
        return {
            'success': True, 
            'message': 'I\'m not sure how to help with that. Try asking me about time, weather, searches, or say "help" for more options.'
        }
