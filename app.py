from flask import Flask, render_template, jsonify
import splunklib.client as client

app = Flask(__name__)

# Splunk 연결 정보
HOST = "10.0.20.20"
PORT = 8089
USERNAME = "admin"
PASSWORD = "유민님의_비밀번호"

def get_splunk_alerts():
    # Splunk 서비스 연결
    service = client.connect(host=HOST, port=PORT, username=USERNAME, password=PASSWORD)
    
    # 최근 발생한 보안 경고(Alert) 검색 쿼리 (예시: 지난 24시간 동안의 인증 실패)
    # 실제 유민님이 설정한 Alert 이름을 쿼리에 넣으세요.
    search_query = "search index=_internal sourcetype=splunkd log_level=ERROR | head 10"
    
    oneshot_results = service.jobs.oneshot(search_query, output_mode="json")
    return oneshot_results

@app.route('/')
def index():
    # 메인 페이지 로드
    return render_template('index.html')

@app.route('/api/alerts')
def api_alerts():
    # 프론트엔드에서 호출할 데이터 API
    data = get_splunk_alerts()
    return data

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)