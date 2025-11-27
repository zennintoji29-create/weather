from flask import Flask, render_template, request
import requests

app = Flask(__name__)
API_KEY = 'e2a289a89fe2bf51f62558de5d39822b'  # ← Replace with your OpenWeatherMap API key

@app.route('/', methods=['GET', 'POST'])
def index():
    weather = None
    error = None
    if request.method == 'POST':
        city = request.form.get('city')
        if city:
            url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'
            response = requests.get(url).json()
            if response.get('cod') == 200:
                weather = {
                    'city': response['name'],
                    'temperature': response['main']['temp'],
                    'humidity': response['main']['humidity'],
                    'description': response['weather'][0]['description'],
                }
            else:
                error = "City not found. Please try again."
        else:
            error = "Please enter a city name."
    return render_template('index.html', weather=weather, error=error)

if __name__ == "__main__":
    app.run(debug=True)
