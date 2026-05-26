# from flask import Flask, request, jsonify
# from src.optimizer_pipeline import optimize_query_pipeline

# app = Flask(__name__)

# @app.route("/optimize", methods=["POST"])
# def optimize():

#     data = request.json
#     query = data["query"]
#     table_size = data.get("table_size", 100000)
#     index_present = data.get("index_present", 0)
#     use_llm = data.get("use_llm", False)

#     result = optimize_query_pipeline(
#         query,
#         table_size,
#         index_present,
#         use_llm
#     )

#     return jsonify(result)

# if __name__ == "__main__":
#     app.run(debug=True)















from flask import Flask, request, jsonify
from flask_cors import CORS
from src.optimizer_pipeline import optimize_query_pipeline
import traceback

app = Flask(__name__)
CORS(app)   # ← THIS LINE IS IMPORTANT

# @app.route("/optimize", methods=["POST"])
# def optimize():

#     data = request.json
#     query = data["query"]
#     table_size = data.get("table_size", 100000)
#     index_present = data.get("index_present", 0)
#     use_llm = data.get("use_llm", False)

#     result = optimize_query_pipeline(
#         query,
#         table_size,
#         index_present,
#         use_llm
#     )

#     return jsonify(result)


@app.route("/optimize", methods=["POST"])
def optimize():

    try:
        data = request.get_json()

        if not data or "query" not in data:
            return jsonify({
                "error": "Invalid request. 'query' field is required."
            }), 400

        query = data.get("query")
        use_llm = data.get("use_llm", False)

        if not isinstance(query, str) or len(query.strip()) == 0:
            return jsonify({
                "error": "Query must be a non-empty string."
            }), 400

        result = optimize_query_pipeline(query, use_llm)

        return jsonify(result), 200

    except Exception as e:
        traceback.print_exc()
        return jsonify({
            "error": "Internal optimization error",
            "message": str(e)
        }), 500
    



@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "AI SQL Optimizer",
        "version": "1.0.0"
    }), 200


@app.route("/model-info", methods=["GET"])
def model_info():
    return jsonify({
        "cost_model": "RandomForestRegressor",
        "strategy_model": "RandomForestClassifier",
        "features_version": "v2",
        "llm_mode": "hybrid",
        "complexity_analysis": True
    }), 200

if __name__ == "__main__":
    app.run(debug=True)