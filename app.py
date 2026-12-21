from flask import Flask, jsonify, request

app = Flask(__name__)

APP_VERSION = "1.0.0"


def get_number_parameter(name):
    """从 URL 查询参数中读取数字。"""
    value = request.args.get(name)

    if value is None:
        raise ValueError(f"缺少参数：{name}")

    try:
        return float(value)
    except ValueError as exc:
        raise ValueError(f"参数 {name} 必须是数字") from exc


@app.get("/")
def index():
    return jsonify(
        {
            "name": "ci-cd-calculator-demo",
            "version": APP_VERSION,
            "status": "running",
        }
    )


@app.get("/health")
def health():
    return jsonify({"status": "healthy"})


@app.get("/api/add")
def add_numbers():
    try:
        a = get_number_parameter("a")
        b = get_number_parameter("b")
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify(
        {
            "operation": "add",
            "a": a,
            "b": b,
            "result": a + b,
        }
    )


@app.get("/api/divide")
def divide_numbers():
    try:
        a = get_number_parameter("a")
        b = get_number_parameter("b")
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    if b == 0:
        return jsonify({"error": "除数不能为0"}), 400

    return jsonify(
        {
            "operation": "divide",
            "a": a,
            "b": b,
            "result": a / b,
        }
    )