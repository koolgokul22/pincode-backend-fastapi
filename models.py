from typing import Annotated
from pydantic import BaseModel, Field

Pincode = Annotated[str, Field(min_length=6, max_length=6, pattern=r"^[0-9]{6}$")]

class PincodeRequest(BaseModel):
    pincode: Pincode

class BulkPincodeRequest(BaseModel):
    pincodes: list[Pincode] = Field(min_length=1, max_length=20)

class PincodeResponse(BaseModel):
    pincode: str
    city: str
    state: str
    district: str


class BulkPincodeResponse(BaseModel):
    status: str
    found: int
    not_found: int
    data: list[PincodeResponse]
    missing: list[str]
