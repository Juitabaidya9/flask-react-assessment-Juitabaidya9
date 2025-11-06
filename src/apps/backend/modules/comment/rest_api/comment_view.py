from flask import request, jsonify
from modules.comment.comment_service import CommentService

class CommentView:
    @staticmethod
    def get_all():
        comments = CommentService.list_comments()
        return jsonify([c.dict() for c in comments]), 200

    @staticmethod
    def get_one(comment_id):
        comment = CommentService.get_comment(comment_id)
        if comment:
            return jsonify(comment.dict()), 200
        return jsonify({"message": "Comment not found"}), 404

    @staticmethod
    def create():
        data = request.get_json()
        comment = CommentService.create_comment(data)
        return jsonify(comment.dict()), 201

    @staticmethod
    def update(comment_id):
        data = request.get_json()
        comment = CommentService.update_comment(comment_id, data)
        if comment:
            return jsonify(comment.dict()), 200
        return jsonify({"message": "Comment not found"}), 404

    @staticmethod
    def delete(comment_id):
        deleted = CommentService.delete_comment(comment_id)
        if deleted:
            return jsonify({"message": "Deleted"}), 200
        return jsonify({"message": "Comment not found"}), 404
