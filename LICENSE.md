# 🌦️ Weather Report App

A simple Python command-line application that fetches real-time weather information for any city using the OpenWeather API.

This project allows users to select which weather details they want to view, making it a beginner-friendly example of working with REST APIs, JSON data, and Python.

---

## ✨ Features

- 🌍 Search weather by city name
- 🌡️ Current temperature
- 🤗 Feels-like temperature
- 💧 Humidity
- 📈 Atmospheric pressure
- 💨 Wind speed
- ☁️ Weather description
- Select multiple weather parameters at once

---

## 🛠️ Built With

- Python 3
- Requests Library
- OpenWeather API

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/weather-report-app.git
cd weather-report-app
```

### 2. Install dependencies

```bash
pip install requests
```

or

```bash
pip install -r requirements.txt
```

---

## 🔑 API Key

This project uses the OpenWeather API.

Create a free account and get your API key from:

https://openweathermap.org/api

Replace the API key in the code with your own.

---

## ▶️ Run the Project

```bash
python weather.py
```

---

## 💻 Example

```
Welcome to the Weather Report App!

Enter the city name:
Delhi

Available data:

1) temperature
2) feels like
3) humidity
4) pressure
5) wind speed
6) description

Enter the data you want (comma separated):

temperature, humidity, description
```

### Output

```
Temperature in Delhi is : 33°C
Humidity in Delhi is : 54%
Weather in Delhi is: scattered clouds
```

---

## 📁 Project Structure

```
weather-report-app/
│
├── weather.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env.example
```

---

## 📚 Concepts Used

- Python Variables
- User Input
- Lists
- Loops
- Conditional Statements
- REST API Requests
- JSON Parsing
- Error Handling

---

## 🚀 Future Improvements

- Use environment variables for API keys
- Better error handling
- Display sunrise and sunset times
- Display weather icons
- Show weather forecast for upcoming days
- Build a graphical user interface (GUI)
- Convert into a Flask or FastAPI web application

---

## 🤝 Contributing

Contributions are welcome.

Feel free to fork this repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Made with ❤️ using Python.
