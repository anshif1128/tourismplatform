"""
Test script for Groq API
"""
import os
from dotenv import load_dotenv

load_dotenv()

try:
    from groq import Groq
    
    # Get API key from environment
    api_key = os.environ.get('GROQ_API_KEY')
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not set. Please set it in your .env file.")
    
    print("Testing Groq API...")
    print("=" * 60)
    
    client = Groq(api_key=api_key)
    
    # List of current Groq models to try (in order of preference)
    models_to_try = [
        "llama-3.3-70b-versatile" # Fallback
    ]
    
    print("\nAttempting to list available models...")
    try:
        models = client.models.list()
        available_models = [m.id for m in models.data]
        print(f"  Found {len(available_models)} available models:")
        for model in available_models[:10]:  # Show first 10
            print(f"    - {model}")
        print("  ...")
        
        # Filter models_to_try to only include available ones
        models_to_try = [m for m in models_to_try if m in available_models]
        if not models_to_try:
            # If none of our preferred models are available, use the first available
            models_to_try = [available_models[0]] if available_models else []
    except Exception as e:
        print(f"  ⚠ Could not list models: {e}")
        print("  Will try default models...")
    
    if not models_to_try:
        print("\n❌ No models available to test")
        exit(1)
    
    print(f"\nTrying models: {', '.join(models_to_try)}")
    print("=" * 60)
    
    success = False
    for model_name in models_to_try:
        try:
            print(f"\nTesting with model: {model_name}")
            completion = client.chat.completions.create(
                model=model_name,
                messages=[
                    {
                        "role": "user",
                        "content": "Do you know about ooty?"
                    }
                ]
            )
            
            response = completion.choices[0].message.content
            print(f"\n✓ Success! Response received:")
            print(f"  {response}")
            print("\n" + "=" * 60)
            print(f"Groq API is working correctly with model: {model_name}")
            success = True
            break
            
        except Exception as e:
            print(f"  ❌ Failed: {e}")
            continue
    
    if not success:
        print("\n❌ All models failed. Please check your API key and model availability.")
        print("Visit https://console.groq.com/docs/models for available models")
    
except ImportError:
    print("❌ groq package not installed")
    print("Install with: pip install groq")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()