from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Hjvhhjvj(Base):
    __tablename__ = "hjvhhjvj"

    id = Column(Integer, primary_key=True, autoincrement=True)


class New(Base):
    __tablename__ = "new"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=True)
    address = Column(String, nullable=True)


class MaysonPlatformAuth(Base):
    __tablename__ = "mayson_platform_auth"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    is_verified = Column(String, nullable=True)
    created_at = Column(Time, server_default=text("now()"))


class Ryvfyrvyfvyrvyfvyrvgyvyvyvyvfyrvyfvyrvf(Base):
    __tablename__ = "ryvfyrvyfvyrvyfvyrvgyvyvyvyvfyrvyfvyrvf"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Bbbytbtybty(Base):
    __tablename__ = "bbbytbtybty"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, nullable=True)


class Gcvhvv(Base):
    __tablename__ = "gcvhvv"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Hjccfghc(Base):
    __tablename__ = "hjccfghc"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Gfccghcch(Base):
    __tablename__ = "gfccghcch"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Cghchgch(Base):
    __tablename__ = "cghchgch"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Vghcch(Base):
    __tablename__ = "vghcch"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Mn(Base):
    __tablename__ = "mn"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Vcccyhccyc(Base):
    __tablename__ = "vcccyhccyc"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Hjvcgcgc(Base):
    __tablename__ = "hjvcgcgc"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Uivyvh(Base):
    __tablename__ = "uivyvh"

    id = Column(Integer, primary_key=True, autoincrement=True)


class Vhchchvhj(Base):
    __tablename__ = "vhchchvhj"

    id = Column(Integer, primary_key=True, autoincrement=True)


