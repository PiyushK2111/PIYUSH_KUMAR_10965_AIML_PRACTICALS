# Name: Piyush Kumar, ERP: 10965

# Experiment 22: Weather Prediction Using Probabilistic Reasoning

def predict_weather(humidity, temperature):

    # Probability scores for each weather condition
    sunny = 0.2
    cloudy = 0.3
    rainy = 0.1

    # Update scores using humidity
    if humidity > 70:
        rainy *= 0.8
        cloudy *= 0.9
        sunny *= 0.2
    else:
        sunny *= 0.8
        cloudy *= 0.5
        rainy *= 0.3

    # Update scores using temperature
    if temperature > 30:
        sunny *= 0.9
        cloudy *= 0.5
        rainy *= 0.4
    elif temperature < 20:
        cloudy *= 0.8
        rainy *= 0.7
        sunny *= 0.3
    else:
        sunny *= 0.7
        cloudy *= 0.8
        rainy *= 0.6

    # Normalize scores
    total = sunny + cloudy + rainy
    sunny = sunny / total
    cloudy = cloudy / total
    rainy = rainy / total
    probabilities = {
        "Sunny": sunny,
        "Cloudy": cloudy,
        "Rainy": rainy
    }
    prediction = max(probabilities, key=probabilities.get)
    print("\nWeather Probabilities:")
    for weather, probability in probabilities.items():
        print(weather, ":", round(probability * 100, 2), "%")
    print("\nPredicted Weather:", prediction)

# Taking observations from the user
humidity = float(input("Enter humidity (%): "))
temperature = float(input("Enter temperature (°C): "))
predict_weather(humidity, temperature)
