from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
RESTA_URL = "http://127.0.0.1:5001/resta"
MULTIPLICACION_URL = "http://127.0.0.1:5002/multiplicacion"

@app.route('/suma', methods=['GET'])
def suma():
    num1 = request.args.get('num1', type=int)
    num2 = request.args.get('num2', type=int)
    num3 = request.args.get('num3', type=int)
    num4 = request.args.get('num4', type=int)
    
    if num1 is None or num2 is None or num3 is None or num4 is None:
        return jsonify({'error': 'Debes proporcionar los cuatro números.'}), 400
    
    suma_total = num1 + num2
    
    # Realizar una solicitud a la API de resta con el resultado de la suma
    response_resta = requests.get(RESTA_URL, params={'resultado_suma': suma_total, 'num3': num3})
    
    if response_resta.status_code != 200:
        return jsonify({'error': 'Error al obtener el resultado de la resta.'}), 500
    
    resultado_resta = response_resta.json().get('resultado')
    
    # Realizar una solicitud a la API de multiplicación con el resultado de la resta
    response_multiplicacion = requests.get(MULTIPLICACION_URL, params={'resultado_resta': resultado_resta, 'num4': num4})
    
    if response_multiplicacion.status_code != 200:
        return jsonify({'error': 'Error al obtener el resultado de la multiplicación.'}), 500
    
    resultado_multiplicacion = response_multiplicacion.json().get('resultado')
    
    return jsonify({'resultado_suma': suma_total, 'resultado_resta': resultado_resta, 'resultado_multiplicacion': resultado_multiplicacion}), 200

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000)
