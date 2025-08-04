from flask import request, jsonify, redirect
from datetime import datetime
from app.models import save_url, get_url, increment_click, get_stats
from app.utils import generate_short_code, is_valid_url
from app import create_app

app = create_app()

@app.route('/')
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@app.route('/api/health')
def api_health():
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })


@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    long_url = data.get('url')

    if not long_url or not is_valid_url(long_url):
        return jsonify({"error": "Invalid or missing URL"}), 400

    short_code = generate_short_code()
    while get_url(short_code):
        short_code = generate_short_code()

    created_at = datetime.utcnow().isoformat()
    save_url(short_code, long_url, created_at)

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

@app.route('/<short_code>', methods=['GET'])
def redirect_url(short_code):
    url_data = get_url(short_code)
    if not url_data:
        return jsonify({"error": "Short URL not found"}), 404

    increment_click(short_code)
    return redirect(url_data["url"], code=302)

@app.route('/api/stats/<short_code>', methods=['GET'])
def stats(short_code):
    url_data = get_stats(short_code)
    if not url_data:
        return jsonify({"error": "Short URL not found"}), 404

    return jsonify({
        "url": url_data["url"],
        "clicks": url_data["clicks"],
        "created_at": url_data["created_at"]
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)