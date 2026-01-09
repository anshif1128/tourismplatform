"""
Script to check AI configuration and test chatbot response
"""
import os
from config import Config

print("\n" + "=" * 60)
print("AI Configuration Check")
print("=" * 60)

# Check if API key is configured
api_key = Config.GEMINI_API_KEY
if api_key:
    print(f"✓ GEMINI_API_KEY is configured")
    print(f"  Key length: {len(api_key)} characters")
    print(f"  Key preview: {api_key[:10]}...{api_key[-5:] if len(api_key) > 15 else ''}")
else:
    print("✗ GEMINI_API_KEY is NOT configured")
    print("  Set it in .env file or environment variable:")
    print("  GEMINI_API_KEY=your-api-key-here")

# Check if google-generativeai is installed
print("\n" + "-" * 60)
try:
    import google.generativeai as genai
    print("✓ google-generativeai package is installed")
    
    # Check version
    try:
        version = genai.__version__
        print(f"  Version: {version}")
    except:
        print("  Version: unknown")
    
    # Try to configure if API key exists
    if api_key:
        try:
            genai.configure(api_key=api_key)
            print("✓ Gemini API configured successfully")
            
            # Try to list models (this will fail if API key is invalid)
            try:
                models = genai.list_models()
                print("✓ API key is valid - can access Gemini API")
                print(f"  Found {len(list(models))} models available")
            except Exception as e:
                print(f"✗ API key might be invalid: {str(e)[:100]}")
        except Exception as e:
            print(f"✗ Error configuring Gemini API: {str(e)}")
    else:
        print("⚠ Cannot test API without API key")
        
except ImportError:
    print("✗ google-generativeai package is NOT installed")
    print("  Install it with: pip install google-generativeai")

# Test chatbot response function
print("\n" + "-" * 60)
print("Testing Chatbot Response Function")
print("-" * 60)

try:
    from services.ai_service import chatbot_response, GEMINI_AVAILABLE
    
    print(f"\nGEMINI_AVAILABLE: {GEMINI_AVAILABLE}")
    
    # Test with a simple message
    test_message = "Tell me about Tamil Nadu"
    print(f"\nTest message: '{test_message}'")
    print("Generating response...")
    
    response = chatbot_response(test_message)
    
    print(f"\nResponse received:")
    print(f"  Length: {len(response)} characters")
    print(f"  Preview: {response[:200]}...")
    
    # Check if it's a rule-based response (hardcoded)
    rule_based_indicators = [
        "Tamil Nadu offers amazing destinations!",
        "Tamil Nadu has excellent transport",
        "I'm here to help with your Tamil Nadu travel questions!"
    ]
    
    is_rule_based = any(indicator in response for indicator in rule_based_indicators)
    
    if is_rule_based:
        print("\n⚠ This appears to be a RULE-BASED (hardcoded) response")
        print("  This means:")
        print("    1. Gemini API is not configured/available, OR")
        print("    2. API call failed and fell back to rule-based")
    else:
        print("\n✓ This appears to be an AI-GENERATED response")
        print("  Gemini API is working!")
        
except Exception as e:
    print(f"\n✗ Error testing chatbot: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("\nTo use AI chatbot:")
print("1. Get a Gemini API key from: https://aistudio.google.com/apikey")
print("2. Add to backend/.env file: GEMINI_API_KEY=your-key-here")
print("3. Restart the Flask server")
print("=" * 60 + "\n")
