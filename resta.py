from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/resta', methods=['GET'])
def resta():
    resultado_suma = request.args.get('resultado_suma', type=int)
    num3 = request.args.get('num3', type=int)
    
    if resultado_suma is None or num3 is None:
        return jsonify({'error': 'Debes proporcionar el resultado de la suma y el tercer número.'}), 400
    
    resultado_resta = resultado_suma - num3
    
    return jsonify({'resultado': resultado_resta}), 200

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5001)
