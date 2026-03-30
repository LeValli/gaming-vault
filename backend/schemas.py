from pydantic import BaseModel, conint, constr


class GameBase(BaseModel):
    name: constr(strip_whitespace=True, min_length=1)
    platform: constr(strip_whitespace=True, min_length=1)
    year: conint(ge=1970, le=2100) | None = None
    genre: constr(strip_whitespace=True, min_length=1) | None = None
    publisher: constr(strip_whitespace=True, min_length=1) | None = None


class GameCreate(GameBase):
    pass


class GameUpdate(BaseModel):
    name: constr(strip_whitespace=True, min_length=1) | None = None
    platform: constr(strip_whitespace=True, min_length=1) | None = None
    year: conint(ge=1970, le=2100) | None = None
    genre: constr(strip_whitespace=True, min_length=1) | None = None
    publisher: constr(strip_whitespace=True, min_length=1) | None = None


class Game(GameBase):
    id: int

    model_config = {"from_attributes": True}
