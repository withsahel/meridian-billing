"""Pydantic models for subscription API."""

from pydantic import BaseModel


class SubscriptionCreate(BaseModel):
    customer_id: str
    tier: str
    billing_period: str
