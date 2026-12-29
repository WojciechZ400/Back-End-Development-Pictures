from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    """return all of data"""
    return jsonify(data), 200

######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    """return picture by id"""
    if id < 0 or id >= len(data):
        return jsonify({"error": "Not found"}), 404
    return jsonify(data[id-1]), 200


######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    """Add picture to data"""
    payload = request.get_json(silent=True)

    picture_id = payload["id"]
    if any(isinstance(item, dict) and item.get("id") == picture_id for item in data):
        return jsonify({"Message": f"picture with id {picture_id} already present"}), 302

    data.append(payload)
    return jsonify(payload), 201

######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    """Update picture in data"""
    if id < 0 or id >= len(data):
        return jsonify({"error": "picture not found"}), 404
    payload = request.get_json(silent=True)
    data[id-1] = payload
    return jsonify(data[id-1]), 200

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    """Delete picture in data"""
    if id < 0 or id >= len(data):
        return jsonify({"error": "picture not found"}), 404
    data.pop(id-1)
    return jsonify(data), 204