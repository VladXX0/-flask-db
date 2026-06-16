from sqlalchemy import Column, Integer, String, DateTime
from .db_session import SqlAlchemyBase
from datetime import datetime


class Record(SqlAlchemyBase):
    __tablename__ = 'records'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, nullable=False)
    score = Column(Integer)  # Только время в секундах
    modified_date = Column(DateTime, default=datetime.now)