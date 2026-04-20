"""
Response Generator Module
Generates natural language responses based on action results
"""

class ResponseGenerator:
    def __init__(self):
        pass
    
    def generate(self, intent_data, action_result):
        """
        Generate natural language response
        
        Args:
            intent_data: Dictionary containing intent and entities
            action_result: Result from action executor
            
        Returns:
            Natural language response string
        """
        intent = intent_data['intent']
        
        # Route to appropriate response generator
        response_generators = {
            'greeting': self.generate_greeting_response,
            'time': self.generate_time_response,
            'date': self.generate_date_response,
            'weather': self.generate_weather_response,
            'search': self.generate_search_response,
            'open_application': self.generate_app_response,
            'play_music': self.generate_music_response,
            'joke': self.generate_joke_response,
            'calculator': self.generate_calculator_response,
            'reminder': self.generate_reminder_response,
            'news': self.generate_news_response,
            'help': self.generate_help_response,
            'thank_you': self.generate_thank_you_response,
            'general_query': self.generate_general_response,
        }
        
        generator = response_generators.get(intent, self.generate_general_response)
        response = generator(action_result)
        
        return response
    
    def generate_greeting_response(self, result):
        """Generate greeting response"""
        return result.get('message', 'Hello!')
    
    def generate_time_response(self, result):
        """Generate time response"""
        if result['success']:
            return f"The current time is {result['time']}"
        return "Sorry, I couldn't get the time."
    
    def generate_date_response(self, result):
        """Generate date response"""
        if result['success']:
            return f"Today is {result['day']}, {result['date']}"
        return "Sorry, I couldn't get the date."
    
    def generate_weather_response(self, result):
        """Generate weather response"""
        if result['success']:
            location = result.get('location', 'your location')
            # In production, this would include actual weather data
            return f"I would check the weather for {location}, but I need a weather API to be configured. Please add your API key in the config file."
        return "Sorry, I couldn't get the weather information."
    
    def generate_search_response(self, result):
        """Generate search response"""
        if result['success']:
            return f"I've opened a browser to search for {result['query']}"
        return result.get('message', 'Sorry, I couldn\'t perform the search.')
    
    def generate_app_response(self, result):
        """Generate application opening response"""
        if result['success']:
            return f"Opening {result['application']}"
        return result.get('message', 'Sorry, I couldn\'t open that application.')
    
    def generate_music_response(self, result):
        """Generate music response"""
        if result['success']:
            return f"Playing {result['music']} on YouTube"
        return "Sorry, I couldn't play that."
    
    def generate_joke_response(self, result):
        """Generate joke response"""
        if result['success']:
            return result['joke']
        return "Sorry, I'm all out of jokes!"
    
    def generate_calculator_response(self, result):
        """Generate calculator response"""
        if result['success']:
            return f"{result['expression']} equals {result['result']}"
        return result.get('message', 'Sorry, I couldn\'t calculate that.')
    
    def generate_reminder_response(self, result):
        """Generate reminder response"""
        return result.get('message', 'Reminder set!')
    
    def generate_news_response(self, result):
        """Generate news response"""
        if result['success']:
            return "I've opened Google News for you"
        return "Sorry, I couldn't open the news."
    
    def generate_help_response(self, result):
        """Generate help response"""
        if result['success']:
            capabilities = result['capabilities']
            response = "I can help you with many things! Here's what I can do:\n"
            for i, capability in enumerate(capabilities, 1):
                response += f"{i}. {capability}\n"
            return response.strip()
        return "Let me know what you need help with!"
    
    def generate_thank_you_response(self, result):
        """Generate thank you response"""
        return result.get('message', 'You\'re welcome!')
    
    def generate_general_response(self, result):
        """Generate general response"""
        return result.get('message', 'I\'m not sure I understand. Can you rephrase that?')
