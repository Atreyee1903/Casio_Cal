from flask import Flask, request, jsonify
from flask_cors import CORS
import math

app = Flask(__name__)
CORS(app)

# Basic arithmetic operations
@app.route('/api/add', methods=['POST'])
def add():
    """Add two numbers: a + b"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        result = a + b
        return jsonify({'result': result, 'operation': 'add', 'inputs': {'a': a, 'b': b}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/subtract', methods=['POST'])
def subtract():
    """Subtract two numbers: a - b"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        result = a - b
        return jsonify({'result': result, 'operation': 'subtract', 'inputs': {'a': a, 'b': b}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/multiply', methods=['POST'])
def multiply():
    """Multiply two numbers: a * b"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        result = a * b
        return jsonify({'result': result, 'operation': 'multiply', 'inputs': {'a': a, 'b': b}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/divide', methods=['POST'])
def divide():
    """Divide two numbers: a / b"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        
        if b == 0:
            return jsonify({'error': 'Division by zero'}), 400
        
        result = a / b
        return jsonify({'result': result, 'operation': 'divide', 'inputs': {'a': a, 'b': b}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/modulo', methods=['POST'])
def modulo():
    """Modulo operation: a % b"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        
        if b == 0:
            return jsonify({'error': 'Division by zero'}), 400
        
        result = a % b
        return jsonify({'result': result, 'operation': 'modulo', 'inputs': {'a': a, 'b': b}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/power', methods=['POST'])
def power():
    """Power operation: a ** b"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        result = a ** b
        return jsonify({'result': result, 'operation': 'power', 'inputs': {'a': a, 'b': b}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Scientific operations
@app.route('/api/sqrt', methods=['POST'])
def sqrt_op():
    """Square root of a number"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        
        if a < 0:
            return jsonify({'error': 'Cannot calculate square root of negative number'}), 400
        
        result = math.sqrt(a)
        return jsonify({'result': result, 'operation': 'sqrt', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/sin', methods=['POST'])
def sin_op():
    """Sine of a number (in radians)"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        result = math.sin(a)
        return jsonify({'result': result, 'operation': 'sin', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/cos', methods=['POST'])
def cos_op():
    """Cosine of a number (in radians)"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        result = math.cos(a)
        return jsonify({'result': result, 'operation': 'cos', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/tan', methods=['POST'])
def tan_op():
    """Tangent of a number (in radians)"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        result = math.tan(a)
        return jsonify({'result': result, 'operation': 'tan', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/log', methods=['POST'])
def log_op():
    """Natural logarithm (base e) of a number"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        
        if a <= 0:
            return jsonify({'error': 'Logarithm is undefined for non-positive numbers'}), 400
        
        result = math.log(a)
        return jsonify({'result': result, 'operation': 'log', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/log10', methods=['POST'])
def log10_op():
    """Base-10 logarithm of a number"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        
        if a <= 0:
            return jsonify({'error': 'Logarithm is undefined for non-positive numbers'}), 400
        
        result = math.log10(a)
        return jsonify({'result': result, 'operation': 'log10', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/exp', methods=['POST'])
def exp_op():
    """Exponential function (e^a)"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        result = math.exp(a)
        return jsonify({'result': result, 'operation': 'exp', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/factorial', methods=['POST'])
def factorial_op():
    """Factorial of a number"""
    try:
        data = request.get_json()
        a = int(data.get('a', 0))
        
        if a < 0:
            return jsonify({'error': 'Factorial is undefined for negative numbers'}), 400
        
        result = math.factorial(a)
        return jsonify({'result': result, 'operation': 'factorial', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/abs', methods=['POST'])
def abs_op():
    """Absolute value of a number"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        result = abs(a)
        return jsonify({'result': result, 'operation': 'abs', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/degrees', methods=['POST'])
def degrees_op():
    """Convert radians to degrees"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        result = math.degrees(a)
        return jsonify({'result': result, 'operation': 'degrees', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/radians', methods=['POST'])
def radians_op():
    """Convert degrees to radians"""
    try:
        data = request.get_json()
        a = float(data.get('a', 0))
        result = math.radians(a)
        return jsonify({'result': result, 'operation': 'radians', 'inputs': {'a': a}})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Calculator API is running'})

# API documentation
@app.route('/api/docs', methods=['GET'])
def docs():
    """API documentation"""
    documentation = {
        'title': 'Scientific Calculator API',
        'version': '1.0.0',
        'description': 'A Flask-based REST API for performing basic arithmetic and scientific calculations',
        'endpoints': {
            'arithmetic': {
                '/api/add': {'method': 'POST', 'params': {'a': 'number', 'b': 'number'}, 'description': 'Add two numbers'},
                '/api/subtract': {'method': 'POST', 'params': {'a': 'number', 'b': 'number'}, 'description': 'Subtract b from a'},
                '/api/multiply': {'method': 'POST', 'params': {'a': 'number', 'b': 'number'}, 'description': 'Multiply two numbers'},
                '/api/divide': {'method': 'POST', 'params': {'a': 'number', 'b': 'number'}, 'description': 'Divide a by b'},
                '/api/modulo': {'method': 'POST', 'params': {'a': 'number', 'b': 'number'}, 'description': 'Modulo operation (a % b)'},
                '/api/power': {'method': 'POST', 'params': {'a': 'number', 'b': 'number'}, 'description': 'Power operation (a ** b)'},
            },
            'scientific': {
                '/api/sqrt': {'method': 'POST', 'params': {'a': 'number'}, 'description': 'Square root'},
                '/api/sin': {'method': 'POST', 'params': {'a': 'number (radians)'}, 'description': 'Sine'},
                '/api/cos': {'method': 'POST', 'params': {'a': 'number (radians)'}, 'description': 'Cosine'},
                '/api/tan': {'method': 'POST', 'params': {'a': 'number (radians)'}, 'description': 'Tangent'},
                '/api/log': {'method': 'POST', 'params': {'a': 'number'}, 'description': 'Natural logarithm'},
                '/api/log10': {'method': 'POST', 'params': {'a': 'number'}, 'description': 'Base-10 logarithm'},
                '/api/exp': {'method': 'POST', 'params': {'a': 'number'}, 'description': 'Exponential (e^a)'},
                '/api/factorial': {'method': 'POST', 'params': {'a': 'integer'}, 'description': 'Factorial'},
                '/api/abs': {'method': 'POST', 'params': {'a': 'number'}, 'description': 'Absolute value'},
                '/api/degrees': {'method': 'POST', 'params': {'a': 'radians'}, 'description': 'Convert radians to degrees'},
                '/api/radians': {'method': 'POST', 'params': {'a': 'degrees'}, 'description': 'Convert degrees to radians'},
            },
            'utility': {
                '/api/health': {'method': 'GET', 'description': 'Health check'},
                '/api/docs': {'method': 'GET', 'description': 'API documentation'},
            }
        }
    }
    return jsonify(documentation)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
