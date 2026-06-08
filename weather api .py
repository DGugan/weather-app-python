import requests
import datetime

#weather detail fetching
def get_weather(city):

    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print("Error:", e)
        return

    temprature = data["current_condition"][0]["temp_C"]
    humidity = data["current_condition"][0]["humidity"]
    weather = data["current_condition"][0]["weatherDesc"][0]["value"]
    wind = data["current_condition"][0]["windspeedKmph"]

    return temprature, humidity, weather, wind


#saving the history of the city searched
def history(city,temprature,humidity,weather,wind) :
    now=datetime.datetime.now().replace(microsecond=0)
    with open("history.txt","a")as file:
        file.write(f" Time : {now} |City : {city} |Temptrature : {temprature}°C |Humidity : {humidity}% |Weather : {weather} |Wind : {wind} km/h\n")
        print(f"Time : {now} City: {city} | Temperature : {temprature}°C | Humidity : {humidity}% | Weather : {weather} | Wind Speed : {wind} km/h | saved in search history")

#view saved history
def view_history():
    try:
        with open("history.txt","r")as file:
            print("=========Search History=========")
            print(file.read())
    except FileNotFoundError:
        print("No history found")   


#starting loop to start the app
while True:
    print("=========Weather App=========")
    print("1.Search Weather")
    print("2.Search history")
    print("3.Exit")
    print("========================================")
    choise=input("Enter Your Choise:")
    if choise == "1":
        city= input("Enter the city name:")
        if not city.isalpha():
            print("Enter valid city name.")
            continue
        get_weather(city)
        temprature,humidity,weather,wind=get_weather(city)
        history(city,temprature,humidity,weather,wind)
    elif choise=="2":
        view_history()
    elif choise == "3":
        print("Come back when need Bye!!")
        break
    else:
        print("Invalid option")