"""
Manual test script to verify Gemini API key is working
"""
import os

# Try to load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✓ Loaded .env file")
except ImportError:
    print("⚠ python-dotenv not installed, checking environment variables only")
except:
    pass

print("\n" + "=" * 60)
print("Gemini API Key Test")
print("=" * 60)

# Step 1: Check if API key is in environment
api_key = os.environ.get('GEMINI_API_KEY')
if not api_key:
    print("\n❌ GEMINI_API_KEY not found in environment variables")
    print("\nOptions:")
    print("1. Create backend/.env file with:")
    print("   GEMINI_API_KEY=your-api-key-here")
    print("\n2. Or set it in your terminal:")
    print("   Windows PowerShell: $env:GEMINI_API_KEY='your-key'")
    print("   Windows CMD: set GEMINI_API_KEY=your-key")
    print("   Linux/Mac: export GEMINI_API_KEY=your-key")
    exit(1)
else:
    print(f"\n✓ API Key found in environment")
    print(f"  Key length: {len(api_key)} characters")
    print(f"  Key preview: {api_key[:10]}...{api_key[-5:]}")

# Step 2: Check if package is installed
print("\n" + "-" * 60)
print("Checking google-generativeai package...")
try:
    import google.generativeai as genai
    print("✓ google-generativeai package is installed")
    
    try:
        version = genai.__version__
        print(f"  Version: {version}")
    except:
        print("  Version: unknown")
except ImportError:
    print("❌ google-generativeai package NOT installed")
    print("\nInstall it with:")
    print("  pip install google-generativeai")
    exit(1)

# Step 3: Configure the API
print("\n" + "-" * 60)
print("Configuring Gemini API...")
try:
    genai.configure(api_key=api_key)
    print("✓ Gemini API configured successfully")
except Exception as e:
    print(f"❌ Failed to configure Gemini API: {e}")
    exit(1)

# Step 4: Test API call - List models (doesn't require much quota)
print("\n" + "-" * 60)
print("Testing API connection (listing models)...")
try:
    models = list(genai.list_models())
    print(f"✓ API connection successful!")
    print(f"  Found {len(models)} models available")
    
    # Show some available models
    gemini_models = [m.name for m in models if 'gemini' in m.name.lower()]
    if gemini_models:
        print(f"\n  Available Gemini models:")
        for model in gemini_models[:5]:  # Show first 5
            print(f"    - {model}")
except Exception as e:
    print(f"❌ Failed to list models: {e}")
    if "API_KEY_INVALID" in str(e) or "403" in str(e):
        print("\n  ⚠ Your API key appears to be invalid or expired")
        print("     Get a new key from: https://aistudio.google.com/apikey")
    exit(1)

# Step 5: Find correct model name
print("\n" + "-" * 60)
print("Finding available Gemini models...")
try:
    models = list(genai.list_models())
    gemini_models = [m for m in models if 'gemini' in m.name.lower() and 'generateContent' in m.supported_generation_methods]
    
    if gemini_models:
        print(f"  Found {len(gemini_models)} Gemini models that support generateContent:")
        for m in gemini_models[:5]:
            print(f"    - {m.name}")
        
        # Use the first available model
        model_name = gemini_models[0].name
        print(f"\n  Using model: {model_name}")
    else:
        # Fallback to common model names
        print("  No models found via list_models, trying common names...")
        model_name = 'gemini-pro'  # Fallback
        print(f"  Trying: {model_name}")
except Exception as e:
    print(f"  ⚠ Could not list models: {e}")
    model_name = 'gemini-pro'  # Fallback
    print(f"  Using fallback model: {model_name}")

# Step 6: Test actual generation
print("\n" + "-" * 60)
print("Testing actual text generation...")
try:
    model = genai.GenerativeModel(model_name)
    test_prompt = "Say hello in one sentence."
    
    print(f"  Test prompt: '{test_prompt}'")
    print("  Generating response...")
    
    response = model.generate_content(test_prompt)
    
    if hasattr(response, 'text') and response.text:
        response_text = response.text.strip()
        print(f"\n✓ Text generation successful!")
        print(f"  Response: {response_text}")
        print(f"\n🎉 SUCCESS! Your Gemini API key is working correctly!")
    else:
        print("❌ Response received but no text content")
        print(f"  Response object: {response}")
        exit(1)
        
except Exception as e:
    print(f"❌ Failed to generate text: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Step 7: Test chatbot function
print("\n" + "-" * 60)
print("Testing chatbot_response function...")
try:
    from services.ai_service import chatbot_response, GEMINI_AVAILABLE, GEMINI_CONFIGURED
    
    print(f"  GEMINI_AVAILABLE: {GEMINI_AVAILABLE}")
    print(f"  GEMINI_CONFIGURED: {GEMINI_CONFIGURED}")
    
    test_message = "Tell me about Tamil Nadu in one sentence"
    print(f"\n  Test message: '{test_message}'")
    
    response = chatbot_response(test_message)
    
    # Check if it's AI-generated or rule-based
    rule_based_indicators = [
        "Tamil Nadu offers amazing destinations!",
        "Tamil Nadu has excellent transport",
        "I'm here to help with your Tamil Nadu travel questions!"
    ]
    
    is_rule_based = any(indicator in response for indicator in rule_based_indicators)
    
    if is_rule_based:
        print(f"\n  ⚠ Response appears to be RULE-BASED (hardcoded)")
        print(f"     This means the chatbot_response function is not using Gemini")
        print(f"     Check if GEMINI_CONFIGURED is True")
    else:
        print(f"\n  ✓ Response appears to be AI-GENERATED!")
        print(f"     Response: {response[:200]}...")
    
except Exception as e:
    print(f"❌ Error testing chatbot_response: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("Test Complete!")
print("=" * 60 + "\n")
