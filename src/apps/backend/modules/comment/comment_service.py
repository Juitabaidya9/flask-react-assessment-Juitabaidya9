from .internal.store.comment_repository import CommentRepository
from .internal.store.comment_model import CommentModel

class CommentService:
    @staticmethod
    def list_comments():
        return CommentRepository.get_all()

    @staticmethod
    def create_comment(data):
        comment = CommentModel(**data)
        return CommentRepository.create(comment)

    @staticmethod
    def get_comment(comment_id):
        return CommentRepository.get_by_id(comment_id)

    @staticmethod
    def update_comment(comment_id, data):
        return CommentRepository.update(comment_id, data)

    @staticmethod
    def delete_comment(comment_id):
        return CommentRepository.delete(comment_id)
