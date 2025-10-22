from flask import Flask, jsonify
import math

app = Flask(__name__)

def calcular_factorial(n):
    """Calcula el factorial de un número entero"""
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    return math.factorial(n)

def es_par_impar(numero):
    """Determina si un número es par o impar"""
    return "par" if numero % 2 == 0 else "impar"

@app.route('/numero/<int:n>', methods=['GET'])
def procesar_numero(n):
    """
    Endpoint que recibe un número entero y devuelve:
    - El número recibido
    - Su factorial
    - Si el factorial es par o impar
    """
    try:
        # Calcular el factorial
        factorial = calcular_factorial(n)
        
        if factorial is None:
            return jsonify({
                "error": "No se puede calcular el factorial de números negativos",
                "numero_recibido": n
            }), 400
        
        # Determinar si el factorial es par o impar
        etiqueta = es_par_impar(factorial)
        
        # Crear la respuesta JSON
        respuesta = {
            "numero_recibido": n,
            "factorial": factorial,
            "etiqueta": etiqueta
        }
        
        return jsonify(respuesta)
    
    except Exception as e:
        return jsonify({
            "error": f"Error interno del servidor: {str(e)}",
            "numero_recibido": n
        }), 500

@app.route('/', methods=['GET'])
def saludar():
    """Endpoint de bienvenida"""
    return jsonify({
        "mensaje": "Microservicio de cálculo de factorial",
        "endpoint_principal": "/numero/<int:n>",
        "ejemplo": "/numero/5"
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint para verificar el estado del servicio"""
    return jsonify({
        "status": "healthy",
        "service": "factorial-microservice"
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
