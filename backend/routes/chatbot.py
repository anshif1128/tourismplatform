from flask import Blueprint, request, jsonify
from services.ai_service import chatbot_response

chatbot_bp = Blueprint('chatbot', __name__)

@chatbot_bp.route('/chatbot', methods=['POST'])
def chat():
    """Chatbot endpoint - no authentication required"""
    try:
        # Validate request format
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        # Validate and extract data
        message = data.get('message')
        context = data.get('context', [])
        language = data.get('language', 'en')
        
        # Validate message
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        if not isinstance(message, str) or len(message.strip()) == 0:
            return jsonify({'error': 'Message must be a non-empty string'}), 400
        
        # Validate context if provided
        if context is not None and not isinstance(context, list):
            return jsonify({'error': 'Context must be a list or null'}), 400
        
        # Add language preference to message if specified
        if language and language != 'en':
            message = f"[Language: {language}] {message}"
        
        # Get chatbot response
        response_text = chatbot_response(message, context)
        
        # Validate response
        if not response_text:
            response_text = "I'm sorry, I couldn't generate a response. Please try again."
        
        return jsonify({
            'response': str(response_text),
            'language': language
        }), 200
        
    except KeyError as e:
        print(f"Chatbot route error (missing key): {str(e)}")
        return jsonify({'error': f'Missing required field: {str(e)}'}), 400
    except ValueError as e:
        print(f"Chatbot route error (validation): {str(e)}")
        return jsonify({'error': f'Validation error: {str(e)}'}), 400
    except Exception as e:
        print(f"Chatbot route error: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Chatbot error: {str(e)}'}), 500
