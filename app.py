from flask import Flask, render_template, jsonify, request
import subprocess, requests, random
import google.generativeai as genai
app = Flask(__name__)

# Configure Gemini with your NEW API key
genai.configure(api_key="AQ.Ab8RN6LpM6IQIbJzgj1X3VL0aGz675nJORl-pLoiCgj7AcO16Q")

# Facts and tips
FACTS = [
    {"text":"Over 8 million tons of plastic enter the oceans annually.","icon":"🌊"},
    {"text":"150 million children are affected by child labor globally.","icon":"🚸"},
    {"text":"Earth's average temperature has increased by 1°C since pre-industrial times.","icon":"🌡"},
    {"text":"India is the world's second most populous country.","icon":"🇮🇳"},
    {"text":"There are 17 Sustainable Development Goals adopted by the UN.","icon":"🟩"},
    {"text":"Deforestation leads to thousands of species extinctions per year.","icon":"🌳"},
    {"text":"1 in 9 people do not have enough food to eat.","icon":"🍚"}
]
ECO_ACTIONS = [
    {"text":"Carry a cloth bag today!","icon":"🛍️"},
    {"text":"Unplug devices to save power!","icon":"⚡"},
    {"text":"Use a reusable water bottle.","icon":"💧"},
    {"text":"Take public transport.","icon":"🚌"},
    {"text":"Plant a tree in your community.","icon":"🌱"},
    {"text":"Switch to LED bulbs.","icon":"💡"},
    {"text":"Replace one plastic item with reusables.","icon":"♻️"}
]
SDG_QUESTIONS = [
    {"q":"Which SDG aims to end poverty?","options":["1","2","5","7"],"a":"1"},
    {"q":"Which SDG focuses on clean water and sanitation?","options":["6","12","13","15"],"a":"6"},
    {"q":"Gender equality is SDG number?","options":["3","5","9","13"],"a":"5"},
    {"q":"Climate action is which SDG?","options":["13","15","6","5"],"a":"13"},
    {"q":"Quality Education is which SDG?","options":["2","4","12","17"],"a":"4"},
    {"q":"Affordable clean energy is SDG number?","options":["7","10","12","16"],"a":"7"},
    {"q":"Zero Hunger is SDG number?","options":["2","5","9","16"],"a":"2"},
    {"q":"SDG for Life below water?","options":["14","11","13","3"],"a":"14"}
]
SOCIAL_ISSUES = [
    {"title":"Poverty","desc":"Billions face lack of resources.","img":"poverty.jpg","facts":"1 in 10 people live in extreme poverty."},
    {"title":"Child Labour","desc":"Millions of children work instead of study.","img":"child_labour.jpg","facts":"Child labor mostly occurs in agriculture."},
    {"title":"Food Scarcity","desc":"Many are hungry every day.","img":"food.jpg","facts":"Over 820 million people lack enough food."},
    {"title":"Unemployment","desc":"Lack of steady work has serious effects.","img":"unemployment.jpg","facts":"Major economies also face job crises."},
    {"title":"Gender Inequality","desc":"Women and girls face discrimination.","img":"gender.jpg","facts":"Girls are twice as likely to miss school."},
    {"title":"Sanitation Issues","desc":"Billions lack clean toilets.","img":"sanitation.jpg","facts":"Diseases spread where sanitation is poor."}
]

@app.route('/')
def home():
    return render_template('index.html', facts=FACTS)

@app.route('/population')
def population_page():
    return render_template('population.html')

@app.route('/api/population')
def population():
    url = "https://population-by-api-ninjas.p.rapidapi.com/population"
    headers = {
        "x-rapidapi-host": "population-by-api-ninjas.p.rapidapi.com",
        "x-rapidapi-key": "37eb1333bbmshe68ccf13381c5bep18a641jsn6f637b79f682"
    }
    params = {"country": "World"}
    response = requests.get(url, headers=headers, params=params)
    if response.ok:
        data = response.json()
        population = data.get("population", None)
        births_per_sec = 4.2
        deaths_per_sec = 1.8
        return jsonify({'population': population, 'births': births_per_sec, 'deaths': deaths_per_sec})
    else:
        return jsonify({'error': 'API request failed'}), 400

@app.route('/api/predict_population')
def predict_population():
    year = int(request.args.get('year', 2030))
    result = subprocess.run(['compute.exe', str(year)], capture_output=True, text=True)
    pred_pop = int(result.stdout.strip())
    return jsonify({'predicted_population': pred_pop})

@app.route('/population_trend')
def pop_trend():
    years = list(range(2000, 2031, 5))
    numbers = [6_080_000_000, 6_800_000_000, 7_300_000_000, 7_800_000_000, 8_000_000_000, 8_300_000_000, 8_450_000_000]
    return jsonify({"years": years, "numbers": numbers})

@app.route('/environment')
def environment_page():
    return render_template('environment.html')

@app.route('/api/aqi')
def aqi():
    city = request.args.get('city', '').strip()
    # 1. Get latitude and longitude from Nominatim
    nominatim_url = f"https://nominatim.openstreetmap.org/search?format=json&q={city}"
    headers = {"User-Agent": "SustainableApp/1.0 (workingaloksharma@gmail.com)"}
    resp = requests.get(nominatim_url, headers=headers)
    if resp.status_code != 200:
        return jsonify({"status": "fail", "reason": f"Nominatim HTTP {resp.status_code}"})
    try:
        data = resp.json()
    except Exception as e:
        print("Nominatim response not json:", resp.text)
        return jsonify({"status": "fail", "reason": "Invalid Nominatim JSON"})
    if not data:
        return jsonify({"status": "fail", "reason": "City not found"})
    lat = float(data[0]['lat'])
    lon = float(data[0]['lon'])
    # 2. Get AQI from OpenWeatherMap
    owm_url = f"https://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid=efffd044e8dfe2f765f4c47bdcdd4095"
    owm_resp = requests.get(owm_url)
    if owm_resp.status_code != 200:
        print("OWM fail:", owm_resp.text)
        return jsonify({"status": "fail", "reason": f"OWM HTTP {owm_resp.status_code}"})
    try:
        owm_json = owm_resp.json()
    except Exception as e:
        print("OWM not json:", owm_resp.text)
        return jsonify({"status": "fail", "reason": "Invalid OWM JSON"})
    if not owm_json.get("list"):
        print("OWM no data:", owm_json)
        return jsonify({"status": "fail", "reason": "No AQI data"})
    aqi_num = owm_json["list"][0]["main"]["aqi"]
    levels = {
        1: ("green", "Good 😊"),
        2: ("yellow", "Fair"),
        3: ("orange", "Moderate"),
        4: ("red", "Poor"),
        5: ("purple", "Very Poor")
    }
    color, advice = levels.get(aqi_num, ("gray", "Unknown"))
    return jsonify({
      "status": "success",
      "aqi": aqi_num,
      "color": color,
      "advice": advice,
      "lat": lat,
      "lon": lon
    })

@app.route('/sustainable')
def sustainable_page():
    return render_template('sustainable.html', sdg_questions=SDG_QUESTIONS)

@app.route('/api/sdg_quiz', methods=["GET"])
def sdg_quiz():
    questions = random.sample(SDG_QUESTIONS, 5)
    return jsonify({"questions":questions})

@app.route('/eco_action')
def eco_action():
    tip = random.choice(ECO_ACTIONS)
    return jsonify({"tip":tip["text"],"icon":tip["icon"]})

@app.route('/facts')
def facts():
    fact = random.choice(FACTS)
    return jsonify({"text":fact["text"],"icon":fact["icon"]})

@app.route('/social')
def social_page():
    return render_template('social.html', cards=SOCIAL_ISSUES)

@app.route('/maps')
def maps_page():
    return render_template('maps.html')

@app.route('/api/social_cards')
def social_cards():
    return jsonify(SOCIAL_ISSUES)

@app.route('/chatbot')
def chatbot_page():
    return render_template('chatbot.html')

# ========== CHATBOT ROUTE - USING ACTIVE GEMINI MODELS ==========
@app.route('/api/chatbot', methods=['POST'])
def chatbot():
    try:
        user_msg = request.json.get('message', '')
        if not user_msg:
            return jsonify({"response": "Please type a message!"})
        
        # List of ACTIVE model names
        models_to_try = [
            'gemini-2.5-flash',        # Latest stable GA model 
            'gemini-1.5-flash',        # Stable fallback
            'gemini-1.5-flash-002',    # Version-locked stable 
            'gemini-1.5-flash-8b',     # Lightweight version 
            'gemini-2.5-pro'           # For complex tasks
        ]
        
        bot_reply = None
        last_error = None
        
        for model_name in models_to_try:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content(user_msg)
                bot_reply = response.text
                break  # Success, exit loop
            except Exception as e:
                last_error = str(e)
                continue  # Try next model
        
        if bot_reply:
            return jsonify({"response": bot_reply})
        else:
            # If all models failed
            return jsonify({"response": f"⚠️ API error: {last_error[:100]}. Please try again later."})
        
    except Exception as e:
        error_msg = str(e)
        print("Chatbot Error:", error_msg)
        
        # Check for quota error
        if "429" in error_msg or "quota" in error_msg.lower():
            return jsonify({"response": "⚠️ Daily API limit reached! Please try again tomorrow. 🌙"})
        else:
            return jsonify({"response": f"Sorry, an error occurred: {error_msg[:100]}"})
# =========================================================

# ========== DISASTER SIMULATION ROUTE ==========
@app.route('/disasters')
def disasters_page():
    return render_template('disasters.html')
# ===============================================

if __name__ == '__main__':
    app.run(debug=True)