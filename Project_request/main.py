import requests

response = requests.get("https://www.example.com")
print("Código de estado HTTP:", response.status_code)
print("Contenido de la página:")
print(response.text)

