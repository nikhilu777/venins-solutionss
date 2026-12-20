import os
import uuid

from flask import jsonify, render_template, request

from app.blueprints.ai import ai_bp
from app.extensions import db
from app.models import ChatLog
from app.services.ai_service import AIService


@ai_bp.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    if len(message) > 800:
        return jsonify({"error": "Message is too long."}), 400
    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    answer, latency = AIService().answer(message)
    db.session.add(ChatLog(session_id=str(uuid.uuid4()), message_length=len(message), latency_ms=latency))
    db.session.commit()
    return jsonify({"answer": answer, "notice": "AI assistant may make mistakes. Verify important decisions."})


@ai_bp.route("/api/estimate", methods=["POST"])
def estimate():
    if os.getenv("AI_ESTIMATE_ENABLED", "false").lower() != "true":
        return jsonify({"error": "Project estimation is currently unavailable."}), 404
    payload = request.get_json(silent=True) or {}
    requirements = str(payload.get("requirements", "")).strip()
    if len(requirements) < 20 or len(requirements) > 3000:
        return jsonify({"error": "Please provide 20–3000 characters of requirements."}), 400
    return jsonify({
        "estimate": "A non-binding discovery phase is recommended before schedule or budget is confirmed.",
        "notice": "This is an estimate and is not a commitment.",
    })
