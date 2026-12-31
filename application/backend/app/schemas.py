from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    ConfigDict
)


class EmployeeBase(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=100
    )

    email: EmailStr = Field(max_length=255)

    department: str = Field(
        min_length=1,
        max_length=100
    )

    position: str = Field(
        min_length=1,
        max_length=100
    )

    status: Literal["Active", "Inactive"] = "Active"


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(EmployeeBase):
    pass


class EmployeeResponse(EmployeeBase):

    id: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
