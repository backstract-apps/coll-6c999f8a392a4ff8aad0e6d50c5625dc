from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_test(db: Session):

    headers = {}
    headers["Authorization"] = (
        "Bearer v4.public.eyJlbWFpbF9pZCI6ICJmZWxpQHlvcG1haWwuY29tIiwgInVzZXJfaWQiOiAiZjBlZDcyNDAxMDRjNGExODlmYzI2ODA1MzVjNjUwMTQiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogbnVsbCwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJmMGVkNzI0MDEwNGM0YTE4OWZjMjY4MDUzNWM2NTAxNCIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAiZXhwIjogMzUxMTIyODAxOC42NTMyNzE3LCAiZXhwaXJ5X3RpbWUiOiAzNTExMjI4MDE4fSyNc6LeAkjkzi8q9PXb8ELdgPAsoX1ePT61cDCTt3tF0jfhkSaMFYICBusrfVna0GE40eHglhZduXnq4dNBhAs"
    )
    payload = {}
    apiResponse = requests.get(
        "https://cc1fbde45ead-in-south-01.backstract.io/sigma/api/v1/workspace/list",
        headers=headers,
        json=payload if "params" == "raw" else None,
    )
    sadvfbgn = apiResponse.json() if "dict" in ["dict", "list"] else apiResponse.text

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"hgfhfgh": sadvfbgn},
        "value1": None,
        "value2": None,
        "value3": None,
    }
    return res


async def post_user2(db: Session, raw_data: schemas.PostUser2):
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password
    role_id: int = raw_data.role_id

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "role_id": role_id,
            "password": password,
            "username": username,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {"id": id, "name": name, "description": description}.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def post_login_user(db: Session, raw_data: schemas.PostLoginUser):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(
        and_(models.Users.email == email, models.Users.password == password)
    )

    login_record = query.first()

    login_record = (
        (
            login_record.to_dict()
            if hasattr(login_record, "to_dict")
            else vars(login_record)
        )
        if login_record
        else login_record
    )

    bs_jwt_payload = {
        "exp": int(
            (
                datetime.datetime.utcnow() + datetime.timedelta(seconds=100000)
            ).timestamp()
        ),
        "data": login_record,
    }

    jwt_secret_keys_login = jwt.encode(
        bs_jwt_payload,
        "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiYWRtaW4iOnRydWUsImlhdCI6MTUxNjIzOTAyMn0.KMUFsIDTnFmyG3nMiGM6H9FNFUROf3wh7SmqJp-QV30",
        algorithm="HS256",
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {
            "login_record": login_record,
            "jwt_secret_keys_login": jwt_secret_keys_login,
        },
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password
    role_id: int = raw_data.role_id

    record_to_be_added = {
        "email": username,
        "role_id": role_id,
        "password": password,
        "username": username,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    user_list: Any = username

    this_list = []  # Creating new list

    # Add element to the list 'this_list'
    this_list.insert(0, username)

    bs_jwt_payload = {
        "exp": int(
            (
                datetime.datetime.utcnow() + datetime.timedelta(seconds=100000)
            ).timestamp()
        ),
        "data": users_inserted_record,
    }

    add_a_record = jwt.encode(
        bs_jwt_payload,
        "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiYWRtaW4iOnRydWUsImlhdCI6MTUxNjIzOTAyMn0.KMUFsIDTnFmyG3nMiGM6H9FNFUROf3wh7SmqJp-QV30",
        algorithm="HS256",
    )

    res = {
        "status": 201,
        "message": "success",
        "data": {"users_inserted_record": users_inserted_record},
        "value1": this_list,
        "value2": username,
        "value3": role_id,
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    name: str = raw_data.name
    description: str = raw_data.description

    record_to_be_added = {"name": name, "description": description}
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
        "value1": None,
        "value2": None,
        "value3": None,
    }
    return res


async def post_document(db: Session, document: UploadFile):

    bucket_name = "backstract-testing"
    region_name = "ap-south-1"
    file_path = "resources"

    s3_client = boto3.client(
        "s3",
        aws_access_key_id="AKIATET5D5CPSTHVVX25",
        aws_secret_access_key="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",
        aws_session_token=None,  # Optional, can be removed if not used
        region_name="ap-south-1",
    )

    # Read file content
    file_content = await document.read()

    name = document.filename
    file_path = file_path + "/" + name

    import mimetypes

    document.file.seek(0)

    content_type = mimetypes.guess_type(name)[0] or "application/octet-stream"
    s3_client.upload_fileobj(
        document.file, bucket_name, name, ExtraArgs={"ContentType": content_type}
    )

    file_type = Path(document.filename).suffix
    file_size = 200

    file_url = f"https://{bucket_name}.s3.amazonaws.com/{name}"

    test = file_url

    res = {
        "status": 201,
        "message": "The request has been successfully",
        "data": {"test": test},
        "value1": None,
        "value2": None,
        "value3": None,
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    xghjgkjkhj = query.first()

    xghjgkjkhj = (
        (xghjgkjkhj.to_dict() if hasattr(xghjgkjkhj, "to_dict") else vars(xghjgkjkhj))
        if xghjgkjkhj
        else xghjgkjkhj
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": xghjgkjkhj},
        "value1": None,
        "value2": None,
        "value3": None,
    }
    return res
