
from pydantic import BaseModel, Field, field_validator



class Item(BaseModel):
    pass
    # name: str = Field(min_length=3, max_length=50)
    # quantity: int = Field(ge=1, le=10_000)
    # price: float = Field(gt=0)
    # tags: list[str] = Field(default_factory=list, max_length=10)