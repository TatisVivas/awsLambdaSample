import requests

# Reemplaza con TU URL de API Gateway
url = "https://boic55gryg.execute-api.us-east-2.amazonaws.com/default/hola_lambda"

params = {
    "nombre": "Tatis"
}

response = requests.get(url, params=params)

print("Código de respuesta:", response.status_code)
print("Respuesta del servidor:")
print(response.text)
