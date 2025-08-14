from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: str
    email: str
    password: str
    role_id: Optional[int]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password: str
    role_id: Optional[int]=None
    class Config:
        from_attributes = True


class Roles(BaseModel):
    name: str
    description: Optional[str]=None


class ReadRoles(BaseModel):
    name: str
    description: Optional[str]=None
    class Config:
        from_attributes = True




class PostUser2(BaseModel):
    username: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoginUser(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True

