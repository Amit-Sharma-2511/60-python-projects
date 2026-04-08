from flask import Flask, render_template, request, jsonify, session
import os
import random
import time

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = 'super_secret'

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '-1'
    return response

# Dummy database logic for the E-commerce site
products = [
    {"id": 1, "name": "Python Developer T-Shirt", "price": 29.99, "category": "Apparel", "img": "👕"},
    {"id": 2, "name": "Mechanical Keyboard", "price": 149.99, "category": "Hardware", "img": "⌨️"},
    {"id": 3, "name": "Dark Mode Coffee Mug", "price": 18.50, "category": "Accessories", "img": "☕"},
    {"id": 4, "name": "Noise Cancelling Headphones", "price": 299.00, "category": "Audio", "img": "🎧"}
]

@app.route('/')
def home():
    projects = {'Beginner': [], 'Intermediate': [], 'Advanced': []}
    base_dir = "."
    for category in ['Beginner', 'Intermediate', 'Advanced']:
        cat_path = os.path.join(base_dir, category)
        if os.path.exists(cat_path):
            for proj in sorted(os.listdir(cat_path)):
                if os.path.isdir(os.path.join(cat_path, proj)):
                    projects[category].append(proj)
    return render_template('index.html', projects=projects)

@app.route('/run/<category>/<project>')
def run_project(category, project):
    template_path = os.path.join("projects", f"{project}.html")
    project_title = project.split('_', 1)[1].replace('_', ' ') if '_' in project else project
    
    # Check for direct premium template
    if os.path.exists(os.path.join(app.template_folder, template_path)):
        return render_template(template_path, project_title=project_title)
    
    # Determine Archetype for "everything else"
    p_lower = project.lower()
    archetype = 'generic'
    
    games = ['game', 'snake', 'toe', 'hangman', 'rps', 'guess', 'rpg', 'dice', 'rock']
    dashboards = ['tracker', 'visual', 'prediction', 'market', 'stock', 'currency', 'price', 'monitor', 'bmi', 'expense']
    ai_tools = ['recognition', 'neural', 'ai', 'learning', 'nlp', 'vision', 'gesture', 'speech', 'voice']
    
    if any(x in p_lower for x in games): archetype = 'game'
    elif any(x in p_lower for x in dashboards): archetype = 'dashboard'
    elif any(x in p_lower for x in ai_tools): archetype = 'ai'
    
    template_map = {
        'game': 'projects/archetypes/game_archetype.html',
        'dashboard': 'projects/archetypes/dashboard_archetype.html',
        'ai': 'projects/archetypes/ai_archetype.html',
        'generic': 'projects/generic_app.html'
    }
    
    return render_template(template_map.get(archetype), project_title=project_title)

@app.route('/api/guess', methods=['POST'])
def api_guess():
    data = request.json or {}
    if data.get('reset'):
        session['target_number'] = random.randint(1, 100)
        session['attempts'] = 0
        return jsonify({"status": "reset", "msg": "Game reset! Start guessing.", "attempts": 0})
        
    if 'target_number' not in session:
        session['target_number'] = random.randint(1, 100)
        session['attempts'] = 0
        
    try:
        guess = int(data.get('guess'))
    except (TypeError, ValueError):
        return jsonify({"status": "error", "msg": "Invalid number!", "attempts": session.get('attempts', 0)})
        
    target = session['target_number']
    session['attempts'] += 1
    
    if guess == target:
        msg = f"Correct! I was thinking of {target}."
        ans = jsonify({"status": "win", "msg": msg, "attempts": session['attempts']})
        session.pop('target_number', None)
        session.pop('attempts', None)
        return ans
    elif guess < target:
        return jsonify({"status": "low", "msg": "Too low! Try a higher number.", "attempts": session['attempts']})
    else:
        return jsonify({"status": "high", "msg": "Too high! Try a lower number.", "attempts": session['attempts']})

@app.route('/api/calc', methods=['POST'])
def api_calc():
    data = request.json or {}
    op = data.get('operator') or data.get('op')
    try:
        num1 = float(data.get('num1') or data.get('a') or 0)
        num2 = float(data.get('num2') or data.get('b') or 0)
    except (TypeError, ValueError):
        return jsonify({"result": "Error"})
        
    res = 0
    if op == '+': res = num1 + num2
    elif op == '-': res = num1 - num2
    elif op == '*': res = num1 * num2
    elif op == '/': res = num1 / num2 if num2 != 0 else 'Error: Div by zero'
    elif op == '^': res = num1 ** num2
    
    if isinstance(res, float) and res.is_integer():
        res = int(res)
        
    return jsonify({"result": res})

@app.route('/api/bmi', methods=['POST'])
def api_bmi():
    data = request.json or {}
    try:
        weight = float(data.get('weight') or 0)
        height = float(data.get('height') or 1) # avoid div by zero
        if height > 10: height = height / 100 # convert cm to meters if needed
        bmi = weight / (height * height)
        
        category = "Underweight"
        if bmi >= 30: category = "Obese"
        elif bmi >= 25: category = "Overweight"
        elif bmi >= 18.5: category = "Normal"
        
        return jsonify({"bmi": round(bmi, 2), "category": category})
    except:
        return jsonify({"error": "Invalid Input"}), 400

@app.route('/api/currency', methods=['POST'])
def api_currency():
    data = request.json or {}
    amount = float(data.get('amount') or 1)
    base = data.get('from', 'USD').upper()
    to = data.get('to', 'EUR').upper()
    
    # Mock rates relative to USD
    rates = {'USD': 1.0, 'EUR': 0.92, 'GBP': 0.79, 'INR': 83.12, 'JPY': 150.34}
    
    if base in rates and to in rates:
        result = (amount / rates[base]) * rates[to]
        return jsonify({
            "amount": amount,
            "result": round(result, 2),
            "rate": round(rates[to] / rates[base], 4),
            "pair": f"{base}/{to}"
        })
    return jsonify({"error": "Currency not supported"}), 404

@app.route('/api/ecommerce/products', methods=['GET'])
def api_ecommerce_products():
    return jsonify(products)

@app.route('/api/dice', methods=['POST'])
def api_dice():
    data = request.json or {}
    try: sides = int(data.get('sides') or 6)
    except: sides = 6
    return jsonify({"result": random.randint(1, max(1, sides))})

@app.route('/api/password', methods=['POST'])
def api_password():
    data = request.json or {}
    try: length = int(data.get('length') or 12)
    except: length = 12
    import string
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(max(1, length)))
    return jsonify({"password": password})

chat_messages = []
@app.route('/api/chat', methods=['GET', 'POST'])
def api_chat():
    if request.method == 'POST':
        msg = request.json.get('message')
        user = request.json.get('user', 'Anonymous')
        if msg:
            chat_messages.append({"user": user, "text": msg})
            
            if "hi" in msg.lower() or "hlo" in msg.lower() or "hello" in msg.lower():
                reply = "Hi there! I'm PyBot, your server-side friend!"
            else:
                responses = [
                    "That's so interesting!",
                    "Can you tell me more about that?",
                    "Haha, very true!",
                    "I am a Python bot living inside your Flask server.",
                    "Fascinating. What else?",
                    "Agreed."
                ]
                reply = random.choice(responses)
            chat_messages.append({"user": "PyBot 🤖", "text": reply})
        return jsonify({"status": "success"})
    return jsonify(chat_messages[-50:])

@app.route('/api/execute_generic', methods=['POST'])
def api_execute_generic():
    project = request.json.get('project', 'Unknown Module')
    time.sleep(1.5)
    return jsonify({
        "status": "success",
        "message": f"[{project}] successfully executed by Python Server.",
        "latency": random.randint(12, 68),
        "records_processed": random.randint(1523, 9891)
    })

@app.route('/api/quiz', methods=['GET'])
def api_quiz():
    questions = [
        {"q": "Which data structure is immutable in Python?", "options": ["List", "Dictionary", "Tuple", "Set"], "answer": 2},
        {"q": "What does CSS stand for?", "options": ["Computer Style System", "Cascading Style Sheets", "Creative Style Structure", "Cascading System Sheets"], "answer": 1},
        {"q": "Which tag is used for the largest heading in HTML?", "options": ["<heading>", "<h6>", "<h1>", "<head>"], "answer": 2},
        {"q": "What keyword is used to define a function in Python?", "options": ["func", "define", "def", "function"], "answer": 2}
    ]
    return jsonify(questions)

@app.route('/api/recipes', methods=['GET'])
def api_recipes():
    recipes = [
        {"name": "Creamy Tomato Basil Penne", "time": "20 min", "diff": "Easy", "img": "🍝", "desc": "A rich, velvety tomato cream sauce tossed with fresh basil and penne pasta."},
        {"name": "Classic Neapolitan Pizza", "time": "90 min", "diff": "Advanced", "img": "🍕", "desc": "Authentic wood-fired style pizza with San Marzano tomatoes and buffalo mozzarella."},
        {"name": "Avocado Toast Deluxe", "time": "10 min", "diff": "Beginner", "img": "🥑", "desc": "Sourdough toast loaded with smashed avocado, poached egg, and chili flakes."},
        {"name": "Spicy Mango Curry", "time": "45 min", "diff": "Medium", "img": "🍛", "desc": "Sweet and spicy coconut milk curry with fresh mango and vegetables."}
    ]
    return jsonify(recipes)

@app.route('/api/stock/search', methods=['POST'])
def api_stock_search():
    query = request.json.get('query', '')
    if not query: return jsonify([])
    import urllib.request, urllib.parse, json
    try:
        url = f"https://query2.finance.yahoo.com/v1/finance/search?q={urllib.parse.quote(query)}&quotesCount=5&newsCount=0"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        data = json.loads(response.read().decode('utf-8'))
        
        results = []
        for quote in data.get('quotes', []):
            if 'symbol' in quote and 'shortname' in quote:
                results.append({
                    "symbol": quote['symbol'],
                    "name": quote['shortname'],
                    "exchange": quote.get('exchange', 'Market')
                })
        return jsonify(results)
    except Exception as e:
        return jsonify([])

@app.route('/api/stock', methods=['POST'])
def api_stock():
    ticker = request.json.get('ticker', 'AAPL').upper()
    if not ticker: ticker = 'AAPL'
    
    import urllib.request
    import json
    try:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?interval=1d&range=1mo"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        data = json.loads(response.read().decode('utf-8'))
        
        result = data['chart']['result'][0]
        meta = result['meta']
        price = meta['regularMarketPrice']
        prev_close = meta['chartPreviousClose']
        exchange = meta.get('exchangeName', 'Market')
        currency = meta.get('currency', '$')
        
        change_val = price - prev_close
        change_pct = (change_val / prev_close) * 100
        sign = "+" if change_val >= 0 else ""
        
        close_prices = result['indicators']['quote'][0]['close']
        valid_prices = [p for p in close_prices[-10:] if p is not None]
        
        if currency == "INR": curr_sym = "₹"
        elif currency == "EUR": curr_sym = "€"
        elif currency == "GBP": curr_sym = "£"
        else: curr_sym = "$"
        
        return jsonify({
            "ticker": ticker,
            "exchange": exchange,
            "price": f"{curr_sym}{price:,.2f}",
            "change": f"{sign}{change_pct:.2f}% Today",
            "history": valid_prices
        })
    except Exception as e:
        return jsonify({"error": f"Invalid Ticker or Network Error"}), 404

@app.route('/api/weather', methods=['POST'])
def api_weather():
    import urllib.request, urllib.parse, json
    data = request.json or {}
    city = data.get('city') or 'London'
    try:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={urllib.parse.quote(city)}&count=1&language=en&format=json"
        geo_req = urllib.request.Request(geo_url, headers={'User-Agent': 'Mozilla/5.0'})
        geo_data = json.loads(urllib.request.urlopen(geo_req).read().decode('utf-8'))
        if not geo_data.get('results'): return jsonify({"error": "City not found"}), 404
        location = geo_data['results'][0]
        
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={location['latitude']}&longitude={location['longitude']}&current_weather=true"
        w_req = urllib.request.Request(weather_url, headers={'User-Agent': 'Mozilla/5.0'})
        current = json.loads(urllib.request.urlopen(w_req).read().decode('utf-8'))['current_weather']
        
        code = current.get('weathercode', 0)
        desc = "Clear"
        if code in [1,2,3]: desc = "Partly Cloudy"
        elif code in [45,48]: desc = "Fog"
        elif code in [51,53,55,56,57,61,63,65,66,67]: desc = "Rain"
        elif code in [71,73,75,77]: desc = "Snow"
        elif code in [80,81,82]: desc = "Showers"
        elif code in [95,96,99]: desc = "Thunderstorm"
        
        return jsonify({"temp": str(current['temperature']), "desc": desc, "city": location['name']})
    except Exception as e:
        return jsonify({"error": "Failed to fetch"}), 500

if __name__ == '__main__':
    app.run(port=8000, debug=True)
