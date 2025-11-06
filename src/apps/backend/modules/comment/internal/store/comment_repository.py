from typing import List, Optional
from modules.application.internal.store.db import Db
from .comment_model import CommentModel


class CommentRepository:
    collection = Db().get_collection("comments")

    @staticmethod
    def find_all() -> List[CommentModel]:
        return [CommentModel(**comment) for comment in CommentRepository.collection.find()]

    @staticmethod
    def create(comment: CommentModel) -> CommentModel:
        result = CommentRepository.collection.insert_one(comment.dict(by_alias=True))
        comment.id = result.inserted_id
        return comment
