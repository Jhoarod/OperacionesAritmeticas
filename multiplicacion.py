from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/multiplicacion', methods=['GET'])
def multiplicacion():
    resultado_resta = request.args.get('resultado_resta', type=int)
    num4 = request.args.get('num4', type=int)
    
    if resultado_resta is None or num4 is None:
        return jsonify({'error': 'Debes proporcionar el resultado de la resta y el cuarto número.'}), 400
    
    resultado_multiplicacion = resultado_resta * num4
    
    return jsonify({'resultado': resultado_multiplicacion}), 200

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5002)
