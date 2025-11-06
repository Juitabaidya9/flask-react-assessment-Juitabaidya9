from typing import Optional, Union
from pydantic import BaseModel, Field
from bson import ObjectId


class CommentModel(BaseModel):
    id: Optional[Union[ObjectId, str]] = Field(default=None, alias="_id")
    text: str
    account_id: str

    class Config:
        arbitrary_types_allowed = True  # Allow arbitrary types like ObjectId