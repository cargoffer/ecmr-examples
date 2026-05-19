"""Webhook handler for Cargoffer ECMR events"""
from flask import Flask, request, jsonify
import os
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ODOO_URL = os.environ.get("ODOO_URL", "http://localhost:8069/xmlrpc/")
ODOO_DB = os.environ.get("ODOO_DB", "db")
ODOO_USER = os.environ.get("ODOO_USER", "admin")
ODOO_PASS = os.environ.get("ODOO_PASS", "password")


@app.route("/webhook/ecmr", methods=["POST"])
def handle_ecmr_webhook():
    """Handle ECMR events from Cargoffer"""
    data = request.json
    
    if not data:
        return jsonify({"error": "No data"}), 400
    
    event = data.get("event")
    ecmr = data.get("ecmr", {})
    service_code = ecmr.get("service_code")
    
    logger.info(f"Received event: {event} for {service_code}")
    
    if event == "ecmr.created":
        pass
    
    elif event == "ecmr.signed":
        pass
    
    elif event == "ecmr.locked":
        logger.info(f"ECMR {service_code} locked")
    
    return jsonify({"status": "ok"})


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)