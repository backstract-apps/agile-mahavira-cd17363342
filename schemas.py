from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MemoryCards(BaseModel):
    user_id: Optional[int]=None
    source_url: Optional[str]=None
    title: Optional[str]=None
    embedding: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMemoryCards(BaseModel):
    user_id: Optional[int]=None
    source_url: Optional[str]=None
    title: Optional[str]=None
    embedding: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DailyInsights(BaseModel):
    user_id: Optional[int]=None
    insight_date: Optional[datetime.date]=None
    reflection_text: Optional[str]=None
    card_count: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadDailyInsights(BaseModel):
    user_id: Optional[int]=None
    insight_date: Optional[datetime.date]=None
    reflection_text: Optional[str]=None
    card_count: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMemoryCards(BaseModel):
    user_id: Optional[int]=None
    source_url: Optional[str]=None
    title: Optional[str]=None
    embedding: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMemoryCardsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    source_url: Optional[str]=None
    title: Optional[str]=None
    embedding: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyInsights(BaseModel):
    user_id: Optional[int]=None
    insight_date: Optional[Any]=None
    reflection_text: Optional[str]=None
    card_count: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyInsightsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    insight_date: Optional[Any]=None
    reflection_text: Optional[str]=None
    card_count: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMemoryCardsIdQueryParams(BaseModel):
    """Query parameter validation for get_memory_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMemoryCardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_memory_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyInsightsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_insights_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyInsightsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_insights_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
