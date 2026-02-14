from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

# داده‌های نمونه
SAMPLE_DATA = {
    'gold': {
        'name': 'طلا (XAUUSD)',
        'price': 2650.50,
        'change': '+1.2%',
        'signal': 'خرید قوی',
        'score': 85,
        'updated': datetime.now().strftime('%Y-%m-%d %H:%M')
    },
    'silver': {
        'name': 'نقره (XAGUSD)',
        'price': 32.75,
        'change': '+2.1%',
        'signal': 'خرید',
        'score': 78,
        'updated': datetime.now().strftime('%Y-%m-%d %H:%M')
    }
}

@app.route('/')
def index():
    return render_template('index.html', 
                         analyses=SAMPLE_DATA,
                         last_update=datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

@app.route('/api/analysis/<symbol>')
def api_analysis(symbol):
    if symbol in SAMPLE_DATA:
        return jsonify({"success": True, "data": SAMPLE_DATA[symbol]})
    return jsonify({"success": False, "error": "Not found"}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)