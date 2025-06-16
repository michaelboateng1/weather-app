from flask import Flask, render_template, request
from weather import get_weather
from pprint import pprint

app = Flask(__name__)

@app.route('/')
@app.route('/index')
def index():
    return render_template('/index.html')

@app.route('/weather')
def weather():
    city = request.args.get('city')
    weather_data = get_weather(city)
    pprint(weather_data)
    return render_template('/weather.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port="8000")