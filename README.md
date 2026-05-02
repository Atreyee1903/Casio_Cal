# Scientific Calculator API

A simple Flask-based REST API that performs basic arithmetic and scientific calculations.

## Features

- **Arithmetic Operations**: Addition, subtraction, multiplication, division, modulo, power
- **Scientific Operations**: Trigonometric functions (sin, cos, tan), logarithms (natural, base-10), exponential, square root, factorial
- **Utility Functions**: Absolute value, degree/radian conversion
- **CORS Enabled**: Can be called from frontend applications
- **Health Check**: Endpoint to verify API is running
- **API Documentation**: Built-in endpoint for API reference

## Installation

1. Clone or navigate to the project directory:
```bash
cd calculator_API
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - **Windows**:
   ```bash
   venv\Scripts\activate
   ```
   - **macOS/Linux**:
   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

```bash
python app.py
```

The API will start on `http://localhost:5000`

## Usage Examples

### Health Check
```bash
curl http://localhost:5000/api/health
```

### API Documentation
```bash
curl http://localhost:5000/api/docs
```

### Addition
```bash
curl -X POST http://localhost:5000/api/add \
  -H "Content-Type: application/json" \
  -d '{"a": 10, "b": 5}'
```

Response:
```json
{
  "result": 15,
  "operation": "add",
  "inputs": {"a": 10, "b": 5}
}
```

### Square Root
```bash
curl -X POST http://localhost:5000/api/sqrt \
  -H "Content-Type: application/json" \
  -d '{"a": 16}'
```

Response:
```json
{
  "result": 4.0,
  "operation": "sqrt",
  "inputs": {"a": 16}
}
```

### Sine (in radians)
```bash
curl -X POST http://localhost:5000/api/sin \
  -H "Content-Type: application/json" \
  -d '{"a": 1.5708}'
```

Response:
```json
{
  "result": 1.0,
  "operation": "sin",
  "inputs": {"a": 1.5708}
}
```

### Factorial
```bash
curl -X POST http://localhost:5000/api/factorial \
  -H "Content-Type: application/json" \
  -d '{"a": 5}'
```

Response:
```json
{
  "result": 120,
  "operation": "factorial",
  "inputs": {"a": 5}
}
```

## API Endpoints

### Arithmetic Operations
- `POST /api/add` - Add two numbers (params: `a`, `b`)
- `POST /api/subtract` - Subtract (params: `a`, `b`)
- `POST /api/multiply` - Multiply (params: `a`, `b`)
- `POST /api/divide` - Divide (params: `a`, `b`)
- `POST /api/modulo` - Modulo (params: `a`, `b`)
- `POST /api/power` - Power (params: `a`, `b`)

### Scientific Operations
- `POST /api/sqrt` - Square root (param: `a`)
- `POST /api/sin` - Sine in radians (param: `a`)
- `POST /api/cos` - Cosine in radians (param: `a`)
- `POST /api/tan` - Tangent in radians (param: `a`)
- `POST /api/log` - Natural logarithm (param: `a`)
- `POST /api/log10` - Base-10 logarithm (param: `a`)
- `POST /api/exp` - Exponential e^a (param: `a`)
- `POST /api/factorial` - Factorial (param: `a`)
- `POST /api/abs` - Absolute value (param: `a`)
- `POST /api/degrees` - Convert radians to degrees (param: `a`)
- `POST /api/radians` - Convert degrees to radians (param: `a`)

### Utility Endpoints
- `GET /api/health` - Health check
- `GET /api/docs` - API documentation

## Error Handling

The API includes error handling for:
- Division by zero
- Negative numbers in square root
- Logarithm of non-positive numbers
- Factorial of negative numbers
- Invalid JSON input

## Technologies Used

- **Flask** - Web framework
- **Flask-CORS** - Cross-Origin Resource Sharing
- **Python math module** - Scientific calculations

## Project Structure

```
calculator_API/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
└── README.md          # Documentation
```

## License

MIT License
