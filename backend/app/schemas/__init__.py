from pydantic import BaseModel,Field,ConfigDict
from typing import Any
class ORMModel(BaseModel): model_config=ConfigDict(from_attributes=True)
class Message(BaseModel): message:str
class Paginated(BaseModel): items:list[Any]=Field(default_factory=list); total:int=0; page:int=1; page_size:int=20
class ErrorResponse(BaseModel): detail:str
