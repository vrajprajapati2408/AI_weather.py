
import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
from google import genai
import os

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("please enetr integer!!")
            pass 


def get_cordinate(any):

    url1 = f"https://geocoding-api.open-meteo.com/v1/search?name={any}&count=1&language=en&format=json"
    
    response = requests.get(url1)
    data = response.json()

    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]

    return latitude, longitude

def past_n_days_weather(n):
        city = input("Enter city: ")


        latitude, longitude = get_cordinate(city)

        today = datetime.now()
        week_ago = today - timedelta(days=n)

        start_date = week_ago.strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")

        url = f"https://archive-api.open-meteo.com/v1/archive?latitude={latitude}&longitude={longitude}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max&timezone=auto"
        response = requests.get(url)
        data = response.json()



        daily_data = data['daily']
        
        df = pd.DataFrame({
                'date': daily_data['time'],
                'max_temp': daily_data['temperature_2m_max'],
                'min_temp': daily_data['temperature_2m_min'],
                'rain(mm)': daily_data['precipitation_sum'],
                'wind(kmph)': daily_data['wind_speed_10m_max']
            })

        df['date'] = pd.to_datetime(df['date'])

        return df,city

def draw_graph(df,city,anything):

                plt.figure(figsize=(10, 6))
                plt.plot(df['date'], df[anything], marker='o',label= anything)
                
                plt.xlabel('date')
                plt.ylabel(f'{anything}')
                plt.title(f'{city} {anything} - Past 7 Days')
                plt.legend()
                        
                plt.xticks(rotation=45)
                plt.tight_layout()
                
                plt.savefig(f'AI_weather_{anything}_chart.png')
                
                plt.show()
                plt.close()


def weather_app():
    


        while True:

            print(
            "===========================\n"
            "     Weather Dashboard\n"
            "===========================\n"
            "1. Current Weather\n"
            "2. Past 7 Days Weather\n"
            "3. Temperature Chart\n"
            "4. Weather Statistics\n"
            "5. Ask AI about Weather\n"
            "6. Save Report\n"
            "7. Exit"
        )
            
            Task= get_int("enter number associated with that task you want to do from that dashboard: ")
            if 0< Task <8:


                if Task == 1 :

                    city = input("Enter city: ")
                    
                    latitude, longitude = get_cordinate(city)

                    url2 = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,sunrise,sunset&timezone=auto"

                    response = requests.get(url2)
                    data = response.json()
                    df = pd.DataFrame([data["current"]])

                    print(df)

                elif Task == 2:
                    print("======================\n"
                        " Past 7 Days Weather\n"
                        "======================\n")
                    print(past_n_days_weather(7))

                elif Task == 3:
                    df1, city= past_n_days_weather(7)
                    
                    

                    #1
                    plt.figure(figsize=(10, 6))
                    plt.plot(df1['date'], df1['max_temp'], marker='o',label='max_temp')
                    plt.plot(df1['date'], df1['min_temp'], marker='o',label='min_temp')

                    plt.xlabel('date')
                    plt.ylabel('temprature (°C)')
                    plt.title(f'{city} temperature - Past 7 Days')
                    plt.legend()
                                
                    plt.xticks(rotation=45)
                    plt.tight_layout()
                        
                    plt.savefig(f'AI_weather_temp_chart.png')
                    plt.show()
                    plt.close()
                    print("1")
                    #2
                    print("2")
                    draw_graph(df1,city,"rain(mm)")
                    #3
                    print("3")
                    draw_graph(df1,city,"wind(kmph)")

                elif Task == 4:
                    df1, city= past_n_days_weather(7)
                    
                    print(f"averege max temperature={df1["max_temp"].mean()}°C")
                    print(f"averege max temperature={df1["min_temp"].mean()}°C")
                    print(f"max temperature in week={df1["max_temp"].max()}°C")
                    print(f"min temperature in week={df1["min_temp"].min()}°C")
                    print(f"total rain in week={df1["rain(mm)"].sum()} mm")
                    print(f"averege wind speed in week={df1["wind(kmph)"].mean()} kmph")

                elif Task == 5:

                    df, city = past_n_days_weather(get_int("How many days of weather do you want to analyze?"))
                    
                            
                    
                    weather_data = df.to_string(index=False)

                    client = genai.Client(api_key = "AQ.Ab8RN6JJdnv0Q6-YqY2s7BRDT7afp_Dlyemu26HWPwp566wm1w")

                    while True:
                        question = input("you :")

                        if question.lower()=="exit":
                            break

                        try:
                            responce = client.models.generate_content(
                                model = "gemini-3.6-flash",
                                contents = f"""You are a professional weather analyst.
                                            Analyze ONLY the weather data below.
                                            If the answer cannot be determined from the data,
                                            say "The provided data is insufficient."

                                            Rules:
                                            1. Do not use outside knowledge.
                                            2. If the answer cannot be related to the weather data, say:
                                            "I cannot answer because the information is not available in the provided weather data."
                                            3. Keep the answer short and clear.

                                            Weather Data:
                                            {weather_data}
                                            User Question:
                                            {question}
                                                            """)
                            print("gemini :",responce.text)
                        except Exception as e :
                            print("gemini error :",e)

                elif Task == 6:
                    #make report 
                    print



                elif Task == 7:
                    print("you succesfully exit the app")
                    break
            else :
                 print("please enter vailid no.!!")


weather_app()
print("vraj")

        
        







       
