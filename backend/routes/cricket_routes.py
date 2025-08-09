from flask import Blueprint, jsonify, request
from simulator.game import start_match
from simulator.utils import load_stats, load_history

cricket_bp = Blueprint("cricket", __name__)

@cricket_bp.route("/start-match", methods=["POST"])
def start_match_route():
    data = request.json
    team1 = data.get("team1", [])
    team2 = data.get("team2", [])
    overs = data.get("overs", 2)
    result = start_match(team1, team2, overs)
    return jsonify(result)

@cricket_bp.route("/stats", methods=["GET"])
def stats():
    return jsonify(load_stats())

@cricket_bp.route("/history", methods=["GET"])
def history():
    return jsonify(load_history())
# routes/cricket_routes.py
from flask import Blueprint, jsonify, request
from simulator.game import start_match
from simulator.utils import load_stats, load_history

cricket_bp = Blueprint("cricket", __name__)

@cricket_bp.route("/ping", methods=["GET"])
def ping():
    return jsonify({"ok": True, "msg": "pong"})

@cricket_bp.route("/start-match", methods=["POST"])
def start_match_route():
    """
    POST JSON body:
    { "team1": ["Player A","Player B",...], "team2": [...], "overs": 2 }
    """
    body = request.get_json(silent=True) or {}
    team1 = body.get("team1", [])
    team2 = body.get("team2", [])
    overs = int(body.get("overs", 2))
    # validate simple
    if not isinstance(team1, list) or not isinstance(team2, list) or len(team1) == 0 or len(team2) == 0:
        return jsonify({"error":"Send team1 and team2 as non-empty lists"}), 400

    result = start_match(team1, team2, overs=overs)
    return jsonify(result)

@cricket_bp.route("/stats", methods=["GET"])
def stats_route():
    return jsonify(load_stats())

@cricket_bp.route("/history", methods=["GET"])
def history_route():
    return jsonify(load_history())
