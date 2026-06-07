from sqlalchemy import Column, String, Boolean, Date, Time, ForeignKey
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)


class Visitor(Base):
    __tablename__ = "visitors"

    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    phno = Column(String(20), nullable=False)
    address = Column(String(255), nullable=True)
    authority = Column(String(100), nullable=False)
    id_type = Column(String(50), nullable=False) # Aadhaar, PAN, DL
    id_number = Column(String(50), nullable=False)
    meeting_status = Column(String(50), default="Pending")
    
    # Timestamps (Optional/Nullable state)
    check_in_date = Column(Date, nullable=True)
    check_in_time = Column(Time, nullable=True)
    check_out_date = Column(Date, nullable=True)
    check_out_time = Column(Time, nullable=True)
    
    checked_out = Column(Boolean, default=False)
    photo_verified = Column(Boolean, default=False)

    profile_photo_url = Column(String(255), nullable=True)
    check_in_photo_url = Column(String(255), nullable=True)
    check_out_photo_url = Column(String(255), nullable=True)
    