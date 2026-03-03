from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from model_config import get_model, MODEL_CONFIG
import os

app = Flask(__name__)
CORS(app)  # 启用 CORS 支持

@app.route('/')
def index():
    return send_from_directory(os.path.dirname(__file__), 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(os.path.dirname(__file__), path)

@app.route('/api/models', methods=['GET'])
def get_models():
    """获取可用模型列表"""
    models = list(MODEL_CONFIG.keys())
    return jsonify({"models": models})

@app.route('/api/chat', methods=['POST'])
def chat():
    """处理对话请求（流式输出）"""
    try:
        data = request.json
        model = data.get('model', 'ollama_cloud_gemini-3-flash')
        message = data.get('message', '')
        
        if not message:
            return jsonify({"error": "消息不能为空"}), 400
        
        # 获取模型实例
        chat_model = get_model(model)
        
        # 生成响应（流式）
        def generate():
            for chunk in chat_model.stream(message):
                yield f"data: {chunk.content}\n\n"
        
        return app.response_class(
            generate(),
            mimetype='text/event-stream'
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)