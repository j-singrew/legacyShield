# models.py
import enum
from uuid import uuid4

from sqlalchemy import (
    Column, String, Integer, Float, Boolean, ForeignKey, Text, JSON, DateTime, Enum, Index
)
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy.sql import func

Base = declarative_base()
#Base ?

# ----------------------------
# Raw ingestion table
# ----------------------------

"""
----------------------------
RawVulnerability - Documentation
----------------------------
TABLE EXPLINATION : External vulnerability ingestion structure.


id -- UNIQUE ID assignened to every valnerability  ,not system correlated.
source_name -- where did this valnerability come from ,name attached to each source.
external_id -- The unique id attached to each public source of valnerabilites information.
raw_json -- the raw valnerability code. 
content_hash -- hash of the raw json. 
ingetion -- Timestamp of ingestion.
mappings -- Relationship variable.

"""

#EXTERNAL VALNERABILITY SOURCE  - PRE normalisation 
class RawVulnerability(Base):
    __tablename__ = "raw_vulnerability"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    source_name = Column(String, nullable=False)
    external_id = Column(String, nullable=True)  # CVE or vendor ID
    raw_json = Column(JSON, nullable=False)
    content_hash = Column(String, nullable=False)
    ingested_at = Column(DateTime(timezone=True), server_default=func.now())
    mappings = relationship("VulnerabilityMapping", back_populates="raw")


# ----------------------------
# Canonical Vulnerability
# ----------------------------
"""
-----------------------------
Vulnerability - Documentation
-----------------------------
TABLE EXPLINATION :



"""
class Vulnerability(Base):
    __tablename__ = "vulnerability"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    cve_id = Column(String, nullable=True, index=True)
    title = Column(Text, nullable=False)
    description = Column(Text, nullable=False)

    severity = Column(String, nullable=True)  # LOW / MEDIUM / HIGH / CRITICAL
    cvss_score = Column(Float, nullable=True)
    cvss_vector = Column(String, nullable=True)

    published_date = Column(DateTime(timezone=True), nullable=True)
    last_modified = Column(DateTime(timezone=True), nullable=True)

    is_inferred = Column(Boolean, default=False)
    confidence_score = Column(Float, default=1.0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    mappings = relationship("VulnerabilityMapping", back_populates="canonical")
    products = relationship("VulnerabilityProduct", back_populates="vulnerability")
    references = relationship("Reference", back_populates="vulnerability")
    weaknesses = relationship("VulnerabilityWeakness", back_populates="vulnerability")
    inferences = relationship("InferenceLink", back_populates="vulnerability")
    embeddings = relationship("Embedding", back_populates="vulnerability")


# ----------------------------
# Mapping from raw to canonical
# ----------------------------
class VulnerabilityMapping(Base):
    __tablename__ = "vulnerability_mapping"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    raw_vulnerability_id = Column(String, ForeignKey("raw_vulnerability.id"), nullable=False)
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)

    match_method = Column(String, nullable=False)  # exact_cve | semantic | inferred
    match_confidence = Column(Float, nullable=False, default=1.0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    raw = relationship("RawVulnerability", back_populates="mappings")
    canonical = relationship("Vulnerability", back_populates="mappings")


# ----------------------------
# Product tables
# ----------------------------
class Product(Base):
    __tablename__ = "product"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vendor = Column(String, nullable=False)
    product_name = Column(String, nullable=False)
    normalized_name = Column(String, nullable=False, index=True)

    vulnerabilities = relationship("VulnerabilityProduct", back_populates="product")


class VulnerabilityProduct(Base):
    __tablename__ = "vulnerability_product"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)
    product_id = Column(String, ForeignKey("product.id"), nullable=False)

    vulnerability = relationship("Vulnerability", back_populates="products")
    product = relationship("Product", back_populates="vulnerabilities")
    versions = relationship("AffectedVersion", back_populates="vulnerability_product")


# ----------------------------
# Version ranges
# ----------------------------
class AffectedVersion(Base):
    __tablename__ = "affected_version"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_product_id = Column(String, ForeignKey("vulnerability_product.id"), nullable=False)

    # Structured start version
    start_major = Column(Integer, nullable=False)
    start_minor = Column(Integer, nullable=False)
    start_patch = Column(Integer, nullable=False)

    # Structured end version
    end_major = Column(Integer, nullable=False)
    end_minor = Column(Integer, nullable=False)
    end_patch = Column(Integer, nullable=False)

    start_inclusive = Column(Boolean, default=True)
    end_inclusive = Column(Boolean, default=True)

    # Raw fallback
    raw_start_version = Column(String, nullable=True)
    raw_end_version = Column(String, nullable=True)

    vulnerability_product = relationship("VulnerabilityProduct", back_populates="versions")

    __table_args__ = (
        Index(
            "ix_vuln_version_range",
            "vulnerability_product_id",
            "start_major", "start_minor", "start_patch",
            "end_major", "end_minor", "end_patch",
        ),
    )


# ----------------------------
# References
# ----------------------------
class Reference(Base):
    __tablename__ = "reference"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)
    url = Column(String, nullable=False)
    source_name = Column(String, nullable=False)

    vulnerability = relationship("Vulnerability", back_populates="references")


# ----------------------------
# Weakness (CWE)
# ----------------------------
class Weakness(Base):
    __tablename__ = "weakness"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    cwe_id = Column(String, nullable=False)
    name = Column(String, nullable=False)

    vulnerabilities = relationship("VulnerabilityWeakness", back_populates="weakness")


class VulnerabilityWeakness(Base):
    __tablename__ = "vulnerability_weakness"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)
    weakness_id = Column(String, ForeignKey("weakness.id"), nullable=False)

    vulnerability = relationship("Vulnerability", back_populates="weaknesses")
    weakness = relationship("Weakness", back_populates="vulnerabilities")


# ----------------------------
# Inference
# ----------------------------
class InferenceLink(Base):
    __tablename__ = "inference_link"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)
    based_on_vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)

    inference_type = Column(String, nullable=False)  # version_match | semantic | dependency
    reason = Column(Text, nullable=True)
    confidence = Column(Float, default=0.5)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    vulnerability = relationship(
        "Vulnerability",
        foreign_keys=[vulnerability_id],
        back_populates="inferences",
    )
    based_on = relationship(
        "Vulnerability",
        foreign_keys=[based_on_vulnerability_id],
    )


# ----------------------------
# Embeddings (Chroma references)
# ----------------------------
class Embedding(Base):
    __tablename__ = "embedding"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)
    embedding_id = Column(String, nullable=False)  # ID in Chroma
    model_name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    vulnerability = relationship("Vulnerability", back_populates="embeddings")



class ComplianceType(enum.Enum):
    POPIA = "POPIA"
    PCI_DSS = "PCI-DSS"
    CYBERCRIMES = "CYBERCRIMES"

class VulnerabilityCompliance(Base):
    __tablename__ = "vulnerability_compliance"
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)
    compliance_type = Column(Enum(ComplianceType))
    section = Column(String, nullable=False)  # e.g., 'Section 19'



class VulnerablePattern(Base):
    __tablename__ = "vulnerable_pattern"
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.id"), nullable=False)
    language = Column(String, nullable=False)        # COBOL / C / PL/I etc.
    pattern_text = Column(Text, nullable=False)      # representative code snippet