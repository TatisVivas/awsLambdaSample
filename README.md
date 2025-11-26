# ☁️ Ejemplo Simple de Cloud Computing  
## AWS Lambda + API Gateway + Google Colab (Cliente Python)

Este proyecto muestra un ejemplo sencillo de Cloud Computing:  
Un programa Python (ejecutado desde Google Colab o local) hace una solicitud HTTP a una API en AWS, la cual invoca una función AWS Lambda que responde con un mensaje personalizado.

---

## ¿Qué hace este proyecto?

1. Un cliente Python envía una solicitud GET con un parámetro.
2. API Gateway recibe la petición.
3. API Gateway invoca la función AWS Lambda.
4. Lambda ejecuta código Python y devuelve un saludo.
5. El cliente imprime la respuesta.

## Arquitectura de Alto Nivel 

```mermaid
flowchart LR
    A[Python Client - Google Colab] -->|GET /?nombre=...| B[API Gateway - AWS]
    B -->|Invoca función| C[AWS Lambda - Python]
    C -->|Respuesta JSON| B
    B -->|Devuelve respuesta| A
```
---

# PASO A PASO (lambda)

## 1. Crear la función Lambda
AWS Console → Lambda → **Create Function**

- Author from scratch  
- Name: `hola_lambda`  
- Runtime: Python 3.12  

Código de ejemplo:

```python
def lambda_handler(event, context):
    nombre = event.get("queryStringParameters", {}).get("nombre", "Visitante")
    return {
        "statusCode": 200,
        "body": f"Hola {nombre}, saludos desde la nube!"
    }

