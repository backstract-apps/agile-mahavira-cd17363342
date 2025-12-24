from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def get_memory_cards_id(db: Session, id: int):

    query = db.query(models.MemoryCards)
    query = query.filter(and_(models.MemoryCards.id == id))

    memory_cards_one = query.first()

    memory_cards_one = (
        (
            memory_cards_one.to_dict()
            if hasattr(memory_cards_one, "to_dict")
            else vars(memory_cards_one)
        )
        if memory_cards_one
        else memory_cards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memory_cards_one": memory_cards_one},
    }
    return res


async def post_memory_cards(db: Session, raw_data: schemas.PostMemoryCards):
    user_id: int = raw_data.user_id
    source_url: str = raw_data.source_url
    title: str = raw_data.title
    embedding: str = raw_data.embedding
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "embedding": embedding,
        "source_url": source_url,
        "created_at_dt": created_at_dt,
    }
    new_memory_cards = models.MemoryCards(**record_to_be_added)
    db.add(new_memory_cards)
    db.commit()
    # db.refresh(new_memory_cards)
    memory_cards_inserted_record = new_memory_cards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memory_cards_inserted_record": memory_cards_inserted_record},
    }
    return res


async def put_memory_cards_id(db: Session, raw_data: schemas.PutMemoryCardsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    source_url: str = raw_data.source_url
    title: str = raw_data.title
    embedding: str = raw_data.embedding
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MemoryCards)
    query = query.filter(and_(models.MemoryCards.id == id))
    memory_cards_edited_record = query.first()

    if memory_cards_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "embedding": embedding,
            "source_url": source_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(memory_cards_edited_record, key, value)

        db.commit()

        # db.refresh(memory_cards_edited_record)

        memory_cards_edited_record = (
            memory_cards_edited_record.to_dict()
            if hasattr(memory_cards_edited_record, "to_dict")
            else vars(memory_cards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memory_cards_edited_record": memory_cards_edited_record},
    }
    return res


async def delete_memory_cards_id(db: Session, id: int):

    query = db.query(models.MemoryCards)
    query = query.filter(and_(models.MemoryCards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        memory_cards_deleted = record_to_delete.to_dict()
    else:
        memory_cards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memory_cards_deleted": memory_cards_deleted},
    }
    return res


async def get_daily_insights_id(db: Session, id: int):

    query = db.query(models.DailyInsights)
    query = query.filter(and_(models.DailyInsights.id == id))

    daily_insights_one = query.first()

    daily_insights_one = (
        (
            daily_insights_one.to_dict()
            if hasattr(daily_insights_one, "to_dict")
            else vars(daily_insights_one)
        )
        if daily_insights_one
        else daily_insights_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_insights_one": daily_insights_one},
    }
    return res


async def post_daily_insights(db: Session, raw_data: schemas.PostDailyInsights):
    user_id: int = raw_data.user_id
    insight_date: datetime.date = convert_to_datetime(raw_data.insight_date)
    reflection_text: str = raw_data.reflection_text
    card_count: int = raw_data.card_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "card_count": card_count,
        "insight_date": insight_date,
        "created_at_dt": created_at_dt,
        "reflection_text": reflection_text,
    }
    new_daily_insights = models.DailyInsights(**record_to_be_added)
    db.add(new_daily_insights)
    db.commit()
    # db.refresh(new_daily_insights)
    daily_insights_inserted_record = new_daily_insights.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_insights_inserted_record": daily_insights_inserted_record},
    }
    return res


async def put_daily_insights_id(db: Session, raw_data: schemas.PutDailyInsightsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    insight_date: datetime.date = convert_to_datetime(raw_data.insight_date)
    reflection_text: str = raw_data.reflection_text
    card_count: int = raw_data.card_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DailyInsights)
    query = query.filter(and_(models.DailyInsights.id == id))
    daily_insights_edited_record = query.first()

    if daily_insights_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "card_count": card_count,
            "insight_date": insight_date,
            "created_at_dt": created_at_dt,
            "reflection_text": reflection_text,
        }.items():
            setattr(daily_insights_edited_record, key, value)

        db.commit()

        # db.refresh(daily_insights_edited_record)

        daily_insights_edited_record = (
            daily_insights_edited_record.to_dict()
            if hasattr(daily_insights_edited_record, "to_dict")
            else vars(daily_insights_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_insights_edited_record": daily_insights_edited_record},
    }
    return res


async def delete_daily_insights_id(db: Session, id: int):

    query = db.query(models.DailyInsights)
    query = query.filter(and_(models.DailyInsights.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        daily_insights_deleted = record_to_delete.to_dict()
    else:
        daily_insights_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_insights_deleted": daily_insights_deleted},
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


async def get_memory_cards(db: Session):

    query = db.query(models.MemoryCards)

    memory_cards_all = query.all()
    memory_cards_all = (
        [new_data.to_dict() for new_data in memory_cards_all]
        if memory_cards_all
        else memory_cards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"memory_cards_all": memory_cards_all},
    }
    return res


async def get_daily_insights(db: Session):

    query = db.query(models.DailyInsights)

    daily_insights_all = query.all()
    daily_insights_all = (
        [new_data.to_dict() for new_data in daily_insights_all]
        if daily_insights_all
        else daily_insights_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_insights_all": daily_insights_all},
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
