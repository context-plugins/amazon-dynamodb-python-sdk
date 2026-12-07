from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .get import Get, GetDict


class TransactGetItem(SdkBaseModel):
    get: Get = Field(alias="Get")


class TransactGetItemDict(TypedDict):
    get: GetDict
