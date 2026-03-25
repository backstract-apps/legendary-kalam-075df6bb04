from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def put_new_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNewId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address

    query = db.query(models.New)
    query = query.filter(and_(models.New.id == id))
    new_edited_record = query.first()

    if new_edited_record:
        for key, value in {"id": id, "name": name, "address": address}.items():
            setattr(new_edited_record, key, value)

        db.commit()

        db.refresh(new_edited_record)

        new_edited_record = (
            new_edited_record.to_dict()
            if hasattr(new_edited_record, "to_dict")
            else vars(new_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_edited_record": new_edited_record},
    }
    return res


async def post_new(
    request: Request,
    db: Session,
    raw_data: schemas.PostNew,
):
    name: str = raw_data.name
    address: str = raw_data.address

    record_to_be_added = {"name": name, "address": address}
    new_new = models.New(**record_to_be_added)
    db.add(new_new)
    db.commit()
    db.refresh(new_new)
    new_inserted_record = new_new.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_inserted_record": new_inserted_record},
    }
    return res


async def get_new_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.New)
    query = query.filter(and_(models.New.id == id))

    new_one = query.first()

    new_one = (
        (new_one.to_dict() if hasattr(new_one, "to_dict") else vars(new_one))
        if new_one
        else new_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_one": new_one},
    }
    return res


async def delete_new_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.New)
    query = query.filter(and_(models.New.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        new_deleted = record_to_delete.to_dict()
    else:
        new_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_deleted": new_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    # define client

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        request_token = param_obj.get("token", "no-token-received-from-backend")
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """ytxtycxtgxrtxghcg"""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 1440),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhaXNod2luZGVyLnNpbmdoQG1heXNvbi5kZXYiLCAidXNlcl9pZCI6ICI0OWMwM2E0YmFmMTQ0YmQ2OGVmY2RmNDEzYzJiOWQ4MyIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICI0OWMwM2E0YmFmMTQ0YmQ2OGVmY2RmNDEzYzJiOWQ4MyIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3NTA0NDQ1NSwgImV4cGlyeV90aW1lIjogMTc3NTA0NDQ1NX2TH3dpx0n_xQS3aMNItdGLKQQ95kFecOGPOjWH2xsVSwDgXDOUnDsUHI6vVEdvf7KO3_4W6NCebs_IwmPM9gcN",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api-release.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_36efa49470bd40eca1dfd0b27e72831e",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    db.refresh(new_mayson_platform_auth)
    post_user_record = new_mayson_platform_auth.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def get_new(request: Request, db: Session):

    query = db.query(models.New)

    new_all = query.all()
    new_all = [new_data.to_dict() for new_data in new_all] if new_all else new_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"new_all": new_all},
    }
    return res
