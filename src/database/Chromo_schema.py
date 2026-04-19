from uuid import uuid4

from sqlalchemy import (
    Column, String, Float, DateTime
)

from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func


Base = declarative_base()


class   VulnerabilityInternal(Base):
    __tablename__ = "vulnerability_internal"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    cve_id = Column(String,unique=True,nullable=True)
    cwe_id = Column(String,unique=True,nullable=True)

    language = Column(String,nullable=False)
    cvss_score = Column(Float,nullable=False)
    severity = Column(String,nullable=True)
    description = Column(String,nullable=True)
    vulnerable_pattern = Column(String,nullable=True)
    remediation = Column(String,nullable=True)

    source = Column(String,nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    

