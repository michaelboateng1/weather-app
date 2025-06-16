import os
import requests
from pprint import pprint
from dotenv import load_dotenv
load_dotenv()

def get_weather(city="Kumasi"):
    try:
        get_data = requests.get(f"https://api.openweathermap.org/data/3.0?city={city}&appid={os.getenv("API_KEY")}").json()
    except ConnectionError:
        print("Please connect to the internt📶")
    return get_data

if __name__ == "__main__":
    pprint(get_weather())
    #while True:
        #print("***** Get Current Weather *****\n")
        #print("Getting data...\n")
        #city = input("Enter a city name...\n")

        #if not bool(city.strip()):
            #pritn("Please enter a correct city name")
            #return

        #weather_data = get_data(city)
        #pprint(weather_data)

        #run_again = input("Do you want to quit?\nEnter q\nDo you want to continue?\nEnter c\n")

        #if run_again == "q":
            #print("We appreciate you for using the app 👏\nLook forward to get in touch again, good bey 👋")
            #os.exit()
        #elif run_again == "c":
            #return 
        #else:
            #return 

