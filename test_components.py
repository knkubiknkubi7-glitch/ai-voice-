"""
Test script for AI Virtual Assistant components
Run this to test individual modules before running the full assistant
"""

def test_tts():
    """Test Text-to-Speech"""
    print("Testing Text-to-Speech...")
    try:
        from text_to_speech import TextToSpeech
        tts = TextToSpeech()
        tts.speak("Hello! Text to speech is working correctly.")
        print("✓ TTS test passed!")
        return True
    except Exception as e:
        print(f"✗ TTS test failed: {e}")
        return False

def test_nlp():
    """Test NLP Processor"""
    print("\nTesting NLP Processor...")
    try:
        from nlp_processor import NLPProcessor
        nlp = NLPProcessor()
        
        test_cases = [
            "What time is it?",
            "Open calculator",
            "Tell me a joke",
            "Search for Python programming"
        ]
        
        for test in test_cases:
            result = nlp.process(test)
            print(f"  Input: {test}")
            print(f"  Intent: {result['intent']}")
            print(f"  Entities: {result['entities']}")
            print()
        
        print("✓ NLP test passed!")
        return True
    except Exception as e:
        print(f"✗ NLP test failed: {e}")
        return False

def test_action_executor():
    """Test Action Executor"""
    print("\nTesting Action Executor...")
    try:
        from action_executor import ActionExecutor
        executor = ActionExecutor()
        
        # Test time intent
        result = executor.execute({'intent': 'time', 'entities': {}})
        print(f"  Time result: {result}")
        
        # Test joke intent
        result = executor.execute({'intent': 'joke', 'entities': {}})
        print(f"  Joke result: {result['joke']}")
        
        print("✓ Action Executor test passed!")
        return True
    except Exception as e:
        print(f"✗ Action Executor test failed: {e}")
        return False

def test_response_generator():
    """Test Response Generator"""
    print("\nTesting Response Generator...")
    try:
        from response_generator import ResponseGenerator
        generator = ResponseGenerator()
        
        intent_data = {'intent': 'time', 'entities': {}}
        action_result = {'success': True, 'time': '10:30 AM'}
        
        response = generator.generate(intent_data, action_result)
        print(f"  Generated response: {response}")
        
        print("✓ Response Generator test passed!")
        return True
    except Exception as e:
        print(f"✗ Response Generator test failed: {e}")
        return False

def test_speech_recognition():
    """Test Speech Recognition (requires microphone)"""
    print("\nTesting Speech Recognition...")
    print("NOTE: This requires a working microphone and will take a few seconds.")
    
    try:
        choice = input("Do you want to test speech recognition? (y/n): ")
        if choice.lower() != 'y':
            print("Skipping speech recognition test.")
            return True
        
        from speech_recognition_module import SpeechRecognizer
        recognizer = SpeechRecognizer()
        
        print("Please say something...")
        text = recognizer.listen()
        
        if text:
            print(f"  Recognized: {text}")
            print("✓ Speech Recognition test passed!")
            return True
        else:
            print("✗ No speech detected")
            return False
            
    except Exception as e:
        print(f"✗ Speech Recognition test failed: {e}")
        print("  Make sure you have a microphone and PyAudio installed.")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("AI VIRTUAL ASSISTANT - COMPONENT TESTS")
    print("="*60)
    print()
    
    results = []
    
    # Run tests
    results.append(("Text-to-Speech", test_tts()))
    results.append(("NLP Processor", test_nlp()))
    results.append(("Action Executor", test_action_executor()))
    results.append(("Response Generator", test_response_generator()))
    results.append(("Speech Recognition", test_speech_recognition()))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{name:25} {status}")
    
    total = len(results)
    passed = sum(1 for _, p in results if p)
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! You're ready to run the assistant.")
        print("Run: python main.py")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        print("Make sure you have installed all requirements:")
        print("  pip install -r requirements.txt")

if __name__ == "__main__":
    main()
