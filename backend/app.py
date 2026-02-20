import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import groq

# .env   ⸮ ȯ  변수 로드
load_dotenv()

app = Flask(__name__)
CORS(app)  #  ⺻ CORS 설정,   ⣳ origin зво

# Groq API 클라이언트 초기화
# API 키는 환경변수에서 자동으로 로드됩니다.
# os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"
try:
    groq_client = groq.Groq(
        api_key=os.environ.get("GROQ_API_KEY"),
    )
    print("Groq client initialized successfully.")
except Exception as e:
    groq_client = None
    print(f"Error initializing Groq client: {e}")
    print("Please make sure the GROQ_API_KEY is set in your .env file.")

@app.route('/api/convert', methods=['POST'])
def convert_text():
    """
    사용자 텍스트를 받아서 업무용 말투로 변환하는 API 엔드포인트
    1단계에서는 실제 AI 연동 대신 더미 응답을 반환합니다.
    """
    if not groq_client:
        return jsonify({"error": "Groq client is not initialized. Check API key."}), 500

    data = request.get_json()
    if not data or 'text' not in data or 'target' not in data:
        return jsonify({"error": "Invalid request. 'text' and 'target' are required."}), 400

    user_text = data.get('text')
    target = data.get('target')

    # (Phase 1 Dummy Response)
    dummy_response = f"입력: '{user_text}'
요청 대상: '{target}'

이것은 1단계의 더미 응답입니다. 3단계에서 실제 AI 변환 로직이 구현될 예정입니다."

    return jsonify({
        "original": user_text,
        "converted": dummy_response,
        "target": target
    })

@app.route('/health', methods=['GET'])
def health_check():
    """
    서버 상태를 확인하는 간단한 엔드포인트
    """
    return jsonify({"status": "ok", "message": "BizTone Converter is running!"})

if __name__ == '__main__':
    # Vercel 환경에서는 이 부분이 실행되지 않습니다.
    # 로컬 개발 시에만 사용됩니다.
    app.run(debug=True, port=5001)
