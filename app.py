from flask import Flask, request, jsonify
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/clean-html', methods=['POST'])
def clean_html():
    try:
        data = request.get_json()
        html = data.get('html', '')
        soup = BeautifulSoup(html, 'html.parser')
        # Получаем только текст, сохраняя пробелы и переносы
        text = soup.get_text(separator='\n', strip=True)
        return jsonify({'text': text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)