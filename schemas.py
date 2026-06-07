import re
from typing import Optional
from datetime import date, time
from fastapi import Form  
from pydantic import BaseModel, EmailStr, Field, model_validator

# --- PRE-DEFINED INDUSTRY REGEXES ---
PASSWORD_REGEX = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
EMAIL_REGEX = r"^[a-zA-Z0-9._%+-]+@(gmail|yahoo|outlook|hotmail)\.com$"
PHONE_REGEX = r"^(?:\+91|0)?[6-9]\d{9}$"

PAN_REGEX = r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$"
AADHAAR_REGEX = r"^[2-9]{1}[0-9]{3}[0-9]{4}[0-9]{4}$"
DL_REGEX = r"^[A-Z]{2}[0-9]{2}[0-9]{4}[0-9]{7}$"

class UserSignup(BaseModel):
    name: str = Field(..., min_length=2)
    email: str
    password: str

    @model_validator(mode="after")
    def validate_user_payload(self):
        if not re.match(EMAIL_REGEX, self.email):
            raise ValueError("Email domain not allowed. Use Gmail, Yahoo, Outlook, or Hotmail.")
        if not re.match(PASSWORD_REGEX, self.password):
            raise ValueError("Password must be 8+ chars with 1 uppercase, 1 lowercase, 1 digit, and 1 special character.")
        return self

class UserLogin(BaseModel):
    username_or_email: str
    password: str

    @classmethod
    def as_form(
        cls,
        username_or_email: str = Form(..., description="Enter Username or Email"),
        password: str = Form(..., description="Enter Password")
    ):
        return cls(username_or_email=username_or_email, password=password)

class UserResponse(BaseModel):
    id: str
    name: str
    email: str

class VisitorBaseResponse(BaseModel):
    id: str
    name: str
    email: str
    authority: str
    check_in_date: Optional[date] = None
    check_in_time: Optional[time] = None
    check_out_date: Optional[date] = None
    check_out_time: Optional[time] = None
    checked_in: bool
    checked_out: bool

    class Config:
        from_attributes = True