from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Hjvhhjvj(BaseModel):
    pass


class ReadHjvhhjvj(BaseModel):
    class Config:
        from_attributes = True


class New(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None


class ReadNew(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class Ryvfyrvyfvyrvyfvyrvgyvyvyvyvfyrvyfvyrvf(BaseModel):
    pass


class ReadRyvfyrvyfvyrvyfvyrvgyvyvyvyvfyrvyfvyrvf(BaseModel):
    class Config:
        from_attributes = True


class Bbbytbtybty(BaseModel):
    email: Optional[str]=None


class ReadBbbytbtybty(BaseModel):
    email: Optional[str]=None
    class Config:
        from_attributes = True


class Gcvhvv(BaseModel):
    pass


class ReadGcvhvv(BaseModel):
    class Config:
        from_attributes = True


class Hjccfghc(BaseModel):
    pass


class ReadHjccfghc(BaseModel):
    class Config:
        from_attributes = True


class Gfccghcch(BaseModel):
    pass


class ReadGfccghcch(BaseModel):
    class Config:
        from_attributes = True


class Cghchgch(BaseModel):
    pass


class ReadCghchgch(BaseModel):
    class Config:
        from_attributes = True


class Vghcch(BaseModel):
    pass


class ReadVghcch(BaseModel):
    class Config:
        from_attributes = True


class Mn(BaseModel):
    pass


class ReadMn(BaseModel):
    class Config:
        from_attributes = True


class Vcccyhccyc(BaseModel):
    pass


class ReadVcccyhccyc(BaseModel):
    class Config:
        from_attributes = True


class Hjvcgcgc(BaseModel):
    pass


class ReadHjvcgcgc(BaseModel):
    class Config:
        from_attributes = True


class Uivyvh(BaseModel):
    pass


class ReadUivyvh(BaseModel):
    class Config:
        from_attributes = True


class Vhchchvhj(BaseModel):
    pass


class ReadVhchchvhj(BaseModel):
    class Config:
        from_attributes = True




class PutNewId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostNew(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNewIdQueryParams(BaseModel):
    """Query parameter validation for get_new_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNewIdQueryParams(BaseModel):
    """Query parameter validation for delete_new_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
