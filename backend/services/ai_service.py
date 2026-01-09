import json
import os
from config import Config
from models import Destination

# Try to import and configure Groq API (optional)
GROQ_AVAILABLE = False
groq_client = None
GROQ_CONFIGURED = False
GROQ_MODEL_NAME = None

try:
    from groq import Groq
    GROQ_AVAILABLE = True
    # Configure Groq API if key is available
    if Config.GROQ_API_KEY:
        try:
            groq_client = Groq(api_key=Config.GROQ_API_KEY)
            GROQ_CONFIGURED = True
            
            # Find available model name
            try:
                models = groq_client.models.list()
                available_models = [m.id for m in models.data]
                
                # Prefer llama-3.3-70b-versatile, then llama-3.1-8b-instant, then mixtral
                preferred_models = [
                    "llama-3.3-70b-versatile",
                    "llama-3.1-8b-instant",
                    "mixtral-8x7b-32768",
                    "llama-3.1-70b-versatile"
                ]
                
                # Find first available preferred model
                for model_name in preferred_models:
                    if model_name in available_models:
                        GROQ_MODEL_NAME = model_name
                        break
                
                # If no preferred model found, use first available
                if not GROQ_MODEL_NAME and available_models:
                    GROQ_MODEL_NAME = available_models[0]
                
                if GROQ_MODEL_NAME:
                    print(f"✓ Groq API configured successfully")
                    print(f"  Using model: {GROQ_MODEL_NAME}")
                else:
                    print("⚠ Warning: No Groq models available")
                    GROQ_CONFIGURED = False
            except Exception as e:
                # If listing models fails, use fallback
                GROQ_MODEL_NAME = "llama-3.3-70b-versatile"
                print(f"✓ Groq API configured (using fallback model: {GROQ_MODEL_NAME})")
                print(f"  Note: Could not list models ({e})")
        except Exception as e:
            print(f"⚠ Warning: Could not configure Groq API: {e}")
            GROQ_CONFIGURED = False
    else:
        print("⚠ Warning: GROQ_API_KEY not set in environment. Using rule-based responses.")
        print("  Set it in .env file: GROQ_API_KEY=your-api-key-here")
        print("  Get API key from: https://console.groq.com/keys")
except ImportError:
    GROQ_AVAILABLE = False
    print("⚠ Warning: groq package not installed. Using rule-based responses.")
    print("  Install with: pip install groq")
except Exception as e:
    GROQ_AVAILABLE = False
    print(f"⚠ Warning: Error initializing Groq: {e}. Using rule-based responses.")

def generate_itinerary(start_date, end_date, preferences):
    """Generate AI-powered personalized itinerary"""
    
    if not GROQ_AVAILABLE or not GROQ_CONFIGURED:
        # Fallback to rule-based generation if no API key or module not available
        if not GROQ_AVAILABLE:
            print("Debug: Using rule-based itinerary (Groq not available)")
        elif not GROQ_CONFIGURED:
            print(f"Debug: Using rule-based itinerary (API key not configured. GROQ_API_KEY={'set' if Config.GROQ_API_KEY else 'not set'})")
        return generate_rule_based_itinerary(start_date, end_date, preferences)
    
    try:
        # Get available destinations
        destinations = Destination.query.all()
        dest_info = [f"{d.name} ({d.category})" for d in destinations[:20]]
        
        prompt = f"""You are a travel itinerary expert for Tamil Nadu, India.

Generate a personalized travel itinerary for Tamil Nadu tourism.

Dates: {start_date} to {end_date}
Preferences: {preferences}

Available destinations (sample): {', '.join(dest_info)}

Create a day-by-day itinerary with:
- Destination names
- Suggested visit times
- Brief notes about each destination

Format as JSON with structure:
{{
    "days": [
        [
            {{"destination_name": "...", "visit_time": "09:00", "notes": "..."}},
            ...
        ],
        ...
    ]
}}

Return ONLY valid JSON, no additional text."""
        
        # Use configured Groq model (or fallback)
        model_name = GROQ_MODEL_NAME or "llama-3.3-70b-versatile"
        
        if not groq_client:
            raise ValueError("Groq client not initialized")
        
        completion = groq_client.chat.completions.create(
            model=model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )
        
        # Extract JSON from response
        if completion.choices and len(completion.choices) > 0:
            response_text = completion.choices[0].message.content.strip()
            
            # Remove markdown code blocks if present
            if response_text.startswith('```'):
                response_text = response_text.split('```')[1]
                if response_text.startswith('json'):
                    response_text = response_text[4:]
                response_text = response_text.strip()
            if response_text.endswith('```'):
                response_text = response_text.rsplit('```', 1)[0].strip()
            
            itinerary = json.loads(response_text)
            return itinerary
        else:
            raise ValueError("Empty response from Groq API")
        
    except Exception as e:
        print(f"AI service error: {e}")
        import traceback
        traceback.print_exc()
        return generate_rule_based_itinerary(start_date, end_date, preferences)

def generate_rule_based_itinerary(start_date, end_date, preferences):
    """Fallback rule-based itinerary generation"""
    from datetime import timedelta
    
    days = (end_date - start_date).days + 1
    destinations = Destination.query.limit(days * 2).all()
    
    itinerary_days = []
    dest_index = 0
    
    for day in range(1, days + 1):
        day_items = []
        for i in range(2):  # 2 destinations per day
            if dest_index < len(destinations):
                dest = destinations[dest_index]
                day_items.append({
                    "destination_name": dest.name,
                    "visit_time": "09:00" if i == 0 else "14:00",
                    "notes": f"Visit {dest.name} - {dest.description[:100] if dest.description else 'Beautiful destination'}"
                })
                dest_index += 1
        itinerary_days.append(day_items)
    
    return {"days": itinerary_days}

def analyze_sentiment(text):
    """Analyze sentiment of review text"""
    try:
        from textblob import TextBlob
        blob = TextBlob(text)
        return blob.sentiment.polarity  # Returns value between -1 and 1
    except:
        return 0.0  # Neutral if analysis fails

def chatbot_response(user_message, context=None):
    """Generate chatbot response using AI"""
    
    # Fallback to rule-based if Groq is not available or not configured
    if not GROQ_AVAILABLE or not GROQ_CONFIGURED:
        if not GROQ_AVAILABLE:
            print("Debug: Using rule-based response (Groq not available)")
        elif not GROQ_CONFIGURED:
            print(f"Debug: Using rule-based response (API key not configured. GROQ_API_KEY={'set' if Config.GROQ_API_KEY else 'not set'})")
        return get_rule_based_response(user_message)
    
    try:
        # Build the conversation messages for Groq API
        messages = []
        
        # Add system instruction
        system_instruction = """You are a helpful tourism assistant for Tamil Nadu, India. 
You help tourists with information about destinations, travel planning, local culture, 
transportation, and general tourism queries. Respond in a friendly and informative manner.
If asked about language, support Tamil, English, and Hindi."""
        
        messages.append({
            "role": "system",
            "content": system_instruction
        })
        
        # Add conversation history if context provided
        if context and isinstance(context, list):
            for msg in context:
                if isinstance(msg, dict):
                    role = msg.get('role', 'user')
                    content = msg.get('content', '')
                    if role in ['user', 'assistant', 'system']:
                        messages.append({
                            "role": role,
                            "content": content
                        })
        
        # Add current user message
        messages.append({
            "role": "user",
            "content": user_message
        })
        
        # Use configured Groq model (or fallback)
        model_name = GROQ_MODEL_NAME or "llama-3.3-70b-versatile"
        
        if not groq_client:
            raise ValueError("Groq client not initialized")
        
        completion = groq_client.chat.completions.create(
            model=model_name,
            messages=messages,
            temperature=0.7
        )
        
        # Check if response has content
        if completion.choices and len(completion.choices) > 0:
            response_text = completion.choices[0].message.content
            if response_text:
                return str(response_text).strip()
            else:
                # Fallback if response format is unexpected
                print("Warning: Unexpected response format from Groq API")
                return get_rule_based_response(user_message)
        else:
            raise ValueError("Empty response from Groq API")
        
    except Exception as e:
        print(f"⚠ Chatbot AI error (falling back to rule-based): {e}")
        import traceback
        traceback.print_exc()
        # Always fallback to rule-based response on error
        return get_rule_based_response(user_message)

def get_rule_based_response(message):
    """Fallback rule-based responses"""
    message_lower = message.lower()
    
    if 'destination' in message_lower or 'place' in message_lower:
        return "Tamil Nadu offers amazing destinations! Popular spots include hill stations like Ooty, historical sites like Madurai Meenakshi Temple, beaches like Marina Beach, and cultural hubs. Would you like specific recommendations?"
    
    if 'transport' in message_lower or 'travel' in message_lower:
        return "Tamil Nadu has excellent transport connectivity including buses, trains, and taxis. I can help you find real-time transport information and routes."
    
    if 'food' in message_lower or 'cuisine' in message_lower:
        return "Tamil Nadu cuisine is famous for dosa, idli, sambar, and biryani. Each region has unique specialties!"
    
    if 'culture' in message_lower or 'tribal' in message_lower:
        return "Tamil Nadu has rich cultural heritage including classical dance, music, and vibrant tribal communities with unique traditions."
    
    return "I'm here to help with your Tamil Nadu travel questions! Ask me about destinations, transportation, accommodations, local culture, or anything else related to tourism."
