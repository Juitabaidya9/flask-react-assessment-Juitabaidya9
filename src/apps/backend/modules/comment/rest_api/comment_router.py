from flask import Blueprint
from .comment_view import CommentView

def create_comment_router():
    comment_bp = Blueprint("comments", __name__)

    comment_bp.route("/", methods=["GET"])(CommentView.get_all)
    comment_bp.route("/", methods=["POST"])(CommentView.create)
    comment_bp.route("/<comment_id>", methods=["GET"])(CommentView.get_one)
    comment_bp.route("/<comment_id>", methods=["PUT"])(CommentView.update)
    comment_bp.route("/<comment_id>", methods=["DELETE"])(CommentView.delete)

    return comment_bp
