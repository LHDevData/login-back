from flask import Flask, request, jsonify
from flask_cors import CORS
import time
import os

app = Flask(__name__)

# Enable CORS. In production, you might want to restrict origins to your Vercel frontend URL.
# For now, keeping it open to ensure it works with the frontend as requested.
CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"success": False, "message": "Dados não fornecidos"}), 400

        # Simulate a small network delay for realism (optional)
        time.sleep(0.5)

        username = data.get('username')
        password = data.get('password')

        # Hardcoded credentials for demonstration
        if username == 'admin' and password == 'password123':
            return jsonify({
                "success": True, 
                "message": "Login realizado com sucesso!",
                "token": "fake-jwt-token-123456"
            }), 200
        else:
            return jsonify({
                "success": False, 
                "message": "Usuário ou senha inválidos"
            }), 401
            
    except Exception as e:
        return jsonify({"success": False, "message": f"Erro interno: {str(e)}"}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    # Use environment variables for port to support various deployment environments
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
