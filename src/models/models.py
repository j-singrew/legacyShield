import enum 
from uuid import uuid4

from sqlalchemy import (
    Column, String, Integer, Float, Boolean, ForeignKey, Text, JSON, DateTime, Enum, Index, UniqueConstraint,LargeBinary

)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from src.db.base import Base

"""
 ________________
|      info      |
|________________|

DB needs Indexing 

"""

class Status(enum.Enum):
    active = "ACTIVE"
    deprecated = "DEPRECATED"
    disabled = "DISABLED"

class Trend(enum.Enum):
    increasing = "INCREASING"
    decreasing = "DECREASING"
    noTrend    = "NO_TREND"


class IndustryType(enum.Enum):
    healthcare = "healthcare"
    finance = "finance"
    telecom = "telecom"
    government = "government"
    retail = "retail"

class DetectionMethod(enum.Enum):
    static = "STATIC"
    dynamic = "DYNAMIC"
    inferred = "INFERRED"
    notSpecified = "NA"
class Direction(enum.Enum):
    one_way = "ONE_WAY"
    bidirectional = "BIDIRECTIONAL"


"""
 _________________
|   Environment   |
|_________________|

"""
class Environment(Base):
    __tablename__ = "environment"

    environment_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    environment_name = Column(String, nullable=False)
    environment_type = Column(String, nullable=False) 
    environment_status = Column(Enum(Status),default=Status.active)


    environment_sensitivity = Column(String, nullable=True)
    environment_trust_score = Column(Float, default=1.0)
    organisation_id = Column(String, ForeignKey("organisation.organisation_id"), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    organisation = relationship("Organisation",back_populates="environment")
    systems = relationship("System", back_populates="environment")

"""
 _________________
|      System     |
|_________________|

"""
class System(Base):
    __tablename__ = "system"

    system_id   = Column(String,primary_key=True, default=lambda: str(uuid4()))
    system_vender = Column(String,nullable=False)
    system_product =  Column(String,nullable=False)
    system_name = Column(String, nullable=False, index=True)
    system_type = Column(String, nullable=False)
    system_version = Column(String,nullable=True)
    is_isolated = Column(Boolean, default=False)
    deprecation_date = Column(DateTime(timezone=True), nullable=True,default=None)
    status = Column(Enum(Status),default=Status.active)
    last_scanned_at = Column(DateTime(timezone=True), nullable=True)

    region_id = Column(String,ForeignKey("region.region_id"),nullable=False)

    system_vulnerability_coefficient = Column(String, nullable=True)
    critical_level =  Column(Integer, default=5)
    trust_score =  Column(Float, default=1.0)
    description = Column(Text, nullable=True)
    
    environment_id = Column(String, ForeignKey("environment.environment_id"), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    environment = relationship("Environment", back_populates="systems")
    outgoing_connections = relationship("SystemConnection", foreign_keys="SystemConnection.source_system_id", back_populates="source_system")
    incoming_connections = relationship("SystemConnection", foreign_keys="SystemConnection.target_system_id", back_populates="target_system")
    vulnerabilities = relationship("SystemVulnerability", back_populates="system")
    nodes = relationship("SystemNode",back_populates="system")
    region = relationship("Region",back_populates="systems")  

"""
 _________________
|SystemConnection |
|_________________|

"""
class SystemConnection(Base):
    __tablename__ = "system_connection"

    connection_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    source_system_id = Column(String, ForeignKey("system.system_id"), nullable=False)
    target_system_id = Column(String, ForeignKey("system.system_id"), nullable=False)


    connection_type = Column(String, nullable=True)  
    protocol = Column(String, nullable=True)         
    last_scanned_at = Column(DateTime(timezone=True), nullable=True)
    connection_trust_score = Column(Float, default=1.0)
    data_sensitivity = Column(String, nullable=True)  
    is_connection_deprecated = Column(Boolean, default=False)
    is_connection_endpoint_deprecated = Column(Boolean, default=False)
    direction = Column(Enum(Direction), default=Direction.one_way)
    status = Column(Enum(Status),default=Status.active)
    self_connection_allowed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    source_system = relationship("System", foreign_keys=[source_system_id], back_populates="outgoing_connections")
    target_system = relationship("System", foreign_keys=[target_system_id], back_populates="incoming_connections")



"""
 _________________
|  Vulnerability  |
|_________________|

"""
class Vulnerability(Base):
    __tablename__ = "vulnerability"



    vulnerability_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    source_id = Column(String, nullable=True)  
    inferred = Column(Boolean, default=False)
    confidence_score = Column(Float, default=0)
    description = Column(String, nullable=False)

    #Fix this vanerbality type must pass actual type data
    vulnerability_type = Column(String, nullable=True)  
    severity = Column(String, nullable=True) 
    cvss_score = Column(Float, nullable=True)
    language = Column(String,nullable=True)

    # NEW FIELDS
    CVE_id = Column(String, nullable=True, unique=True)
    CVE_description = Column(String, nullable=True)

    exploitability_score = Column(Float,nullable=True)
    impact_score = Column(Float,nullable=True)

    obtain_all_privilege = Column(Boolean,nullable=True)
    obtain_user_privilege = Column(Boolean,nullable=True)
    obtain_other_privilege = Column(Boolean,nullable=True)

    published_at = Column(DateTime(timezone=True),nullable=True)
    last_modified_at  = Column(DateTime(timezone=True),nullable=True)
    cvss_vector = Column(String,nullable=True)
    vulnerable_through_dependency= Column(Boolean, default=False)
    vulnerable_internally = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    vulnerability_vendor = Column(String,nullable=True)
    vulnerability_product = Column(String,nullable=True)  
    affected_versions = relationship("VulnerabilityVersion", back_populates="vulnerability")
    systems = relationship("SystemVulnerability", back_populates="vulnerability")
    inferences = relationship("InferenceLink", back_populates="source_vulnerability")
    stats = relationship("VulnerabilityStats",back_populates="vulnerability", uselist=False)
    content = relationship("VulnerabilityContent",back_populates="vulnerability", uselist=False)
    cwes = relationship(
    "CWE",
    secondary="cwe_vulnerability_link",
    back_populates="vulnerabilities"
)
    

class CWE(Base):
    __tablename__ = "cwe"


    cwe_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    CWE_number = Column(String, nullable=False, unique=True)
    CWE_name = Column(String, nullable=False)
    CWE_description = Column(String, nullable=True)
    CWE_consequences = Column(String, nullable=True)
    CWE_mitigations = Column(String, nullable=True)

    vulnerabilities = relationship(
        "Vulnerability",
        secondary="cwe_vulnerability_link",
        back_populates="cwes"
    )


class CWEVulnerabilityLink(Base):
    __tablename__ = "cwe_vulnerability_link"
    __table_args__ = (
        UniqueConstraint("vulnerability_id", "cwe_id"),
    )


    cwe_id = Column(
        String,
        ForeignKey("cwe.cwe_id"),
        primary_key=True
    )

    vulnerability_id = Column(
        String,
        ForeignKey("vulnerability.vulnerability_id"),
        primary_key=True
    )

"""
 _______________________
|  VulnerabilityContent |
|_______________________|

"""
class VulnerabilityContent(Base):
    __tablename__ = "vulnerability_content"
    content_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(
        String,
        ForeignKey("vulnerability.vulnerability_id"),
        nullable=False,
        unique=True
    )

    vulnerable_code = Column(String, nullable=True)
    vulnerability_pattern = Column(String, nullable=True)
    patched_code = Column(String, nullable=True)
    remediation  = Column(String, nullable=True)
    patch_diff = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    vulnerability = relationship("Vulnerability", back_populates="content")
"""
 _______________________
|  VulnerabilityVersion |
|_______________________|

"""
class VulnerabilityVersion(Base):
    __tablename__ = "vulnerability_version"

    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String, ForeignKey("vulnerability.vulnerability_id"), nullable=False)
    version = Column(String, nullable=False)

    vulnerability = relationship("Vulnerability", back_populates="affected_versions")


"""
 _______________________
|  SystemVulnerability  |
|_______________________|

"""
class  SystemVulnerability(Base):
    __tablename__ = "system_vulnerability"




    system_vulnerability_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    system_id = Column(String, ForeignKey("system.system_id"), nullable=False)
    vulnerability_id = Column(String, ForeignKey("vulnerability.vulnerability_id"), nullable=False)

    detection_method = Column(Enum(DetectionMethod),default=DetectionMethod.notSpecified)
    confidence_score = Column(Float, default=1.0)
    status = Column(Enum(Status),default=Status.active)
    notes = Column(Text, nullable=True)

    detected_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    system = relationship("System", back_populates="vulnerabilities")
    vulnerability = relationship("Vulnerability", back_populates="systems")
    inferences = relationship("InferenceLink", back_populates="system_vulnerability")


"""
 _______________________
|     InferenceLink     |
|_______________________|

"""
class InferenceLink(Base):
    __tablename__ = "inference_link"


    inference_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    system_vulnerability_id = Column(String, ForeignKey("system_vulnerability.system_vulnerability_id"), nullable=False)
    source_system_id = Column(String, ForeignKey("system.system_id"), nullable=True)
    source_vulnerability_id = Column(String, ForeignKey("vulnerability.vulnerability_id"), nullable=True)
    connection_id = Column(String, ForeignKey("system_connection.connection_id"), nullable=True)

    inference_type = Column(String, nullable=False)  # e.g., PROPAGATION, SIMILARITY, PATTERN
    confidence_score = Column(Float, default=0.5)
    reasoning = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    hop_count = Column(Integer, default=1)
    path_trace = Column(JSON, nullable=True)
    system_vulnerability = relationship("SystemVulnerability", back_populates="inferences")
    source_system = relationship("System", foreign_keys=[source_system_id])
    source_vulnerability = relationship("Vulnerability", foreign_keys=[source_vulnerability_id])
    connection = relationship("SystemConnection")


"""
 _______________________
|       SystemNode      |
|_______________________|

"""
class SystemNode(Base):
    __tablename__ = "system_node"


    node_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    system_id = Column(String,ForeignKey("system.system_id"), nullable=False)
    node_name = Column(String, nullable=False,index=True)
    node_type = Column(String, nullable=False)
    node_version = Column(String,nullable=True)
    is_isolated = Column(Boolean, default=False)
    is_deprecated = Column(Boolean, default=False)
    deprecation_date = Column(DateTime(timezone=True), nullable=True)
    status = Column(Enum(Status),default=Status.active)


    critical_level =  Column(Integer, default=5)
    trust_score =  Column(Float, default=1.0)
    description = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    last_scanned_at = Column(DateTime(timezone=True), nullable=True)
    system = relationship("System", back_populates="nodes")


"""
 _______________________
|   VulnerabilityStats  |
|_______________________|

"""
class VulnerabilityStats(Base):
    __tablename__ = "vulnerability_stats"


    vulnerability_stat_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    vulnerability_id = Column(String,ForeignKey("vulnerability.vulnerability_id"), nullable=False,index=True)
    systems_affected = Column(Integer, nullable=False, default=0)
    nodes_affected = Column(Integer, nullable=False, default=0)
    total_systems_scanned = Column(Integer, nullable=False, default=0)

    likelihood_score = Column(Float, nullable=True)
    average_severity = Column(Float,nullable=True)
    max_severity = Column(Float,nullable=True)

    known_exploited = Column(Boolean,default=False)
    exploit_count = Column(Integer,nullable=False, default=0)

    first_seen = Column(DateTime(timezone=True), nullable=True)
    last_seen =  Column(DateTime(timezone=True), nullable=True)

    last_exploited =  Column(DateTime(timezone=True), nullable=True)

    vulnerability_trend = Column(Enum(Trend),default=Trend.noTrend,index=True)

    environments_affected =   Column(Integer, nullable=False, default=0)


    propagation_count = Column(Integer,nullable=False,default=0)
    average_hops = Column(Integer,nullable=False,default=0)
    inference_count = Column(Integer,nullable=False,default=0)
    
    false_positive_rate = Column(Float, default=0.0)
    confidence_average = Column(Float, default=0.0)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    vulnerability = relationship("Vulnerability", back_populates="stats")

"""
 _______________________
|     SystemLogging     |
|_______________________|

"""
class SystemLogging(Base):
    __tablename__ = "system_logging"    

    log_id = Column(String, primary_key=True, default=lambda: str(uuid4()))

    event_type = Column(String, nullable=False, index=True)

    system_id = Column(String, ForeignKey("system.system_id"), nullable=True)
    node_id = Column(String, ForeignKey("system_node.node_id"), nullable=True)
    vulnerability_id = Column(String, ForeignKey("vulnerability.vulnerability_id"), nullable=True)

    severity = Column(String, nullable=True)  # INFO, WARN, CRITICAL
    trace_id = Column(String, nullable=True)
    message = Column(Text, nullable=False)
    meta_data = Column(JSON, default=dict) 
    source = Column(String, nullable=True)  # scanner, inference_engine, user, etc.

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

"""
 _______________________
|     Organisation      |
|_______________________|

"""
class Organisation(Base):
    __tablename__ = "organisation"


    organisation_id = Column(String, primary_key=True ,default=lambda: str(uuid4()))
    organisation_type = Column(String,nullable=False)
    industry_type = Column(Enum(IndustryType))
    sub_industry = Column(String ,nullable=False)

     
    status = Column(Enum(Status),default=Status.active)
    languages_used =  relationship("OrganisationLanguages",back_populates="organisation")
    
    environment = relationship("Environment",back_populates="organisation")
    region_links = relationship("OrganisationRegion",back_populates= "organisation")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


"""
 _______________________
|       Languages       |
|_______________________|

"""
class Languages(Base):
    __tablename__ = "languages"
    
    language_id = Column(String, primary_key=True ,default=lambda: str(uuid4()))
    language_name = Column(String,nullable=False)
    normalised_language_name = Column(String,nullable=False,unique=True)


    organisations = relationship("OrganisationLanguages", back_populates="language")
    

"""
 _______________________
|        Region         |
|_______________________|

"""

class Region(Base):
    __tablename__ = "region"


    region_id = Column(String,primary_key=True,default=lambda: str(uuid4()))
    region_name = Column(String,nullable=False)

    organisation_links  = relationship("OrganisationRegion",back_populates="region")
    systems = relationship("System",back_populates="region")
    


"""
 _______________________
| OrganisationLanguages |
|_______________________|

"""
class OrganisationLanguages(Base):
    __tablename__ = "organisation_language"

    organisation_id = Column(String,ForeignKey("organisation.organisation_id"),primary_key=True, nullable=False)
    language_id = Column(String,ForeignKey("languages.language_id"),primary_key=True)


    # optional but useful later
    is_primary = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationships
    organisation = relationship(
        "Organisation",
        back_populates="languages_used"
    )

    language = relationship(
        "Languages",
        back_populates="organisations"
    )

"""
 _______________________
|   OrganisationRegion  |
|_______________________|

"""
class OrganisationRegion(Base):
    __tablename__ = "organisation_region"

    organisation_id = Column(String,ForeignKey("organisation.organisation_id"), primary_key=True, nullable=False)
    region_id = Column(String,ForeignKey("region.region_id"), primary_key=True)

    single_region = Column(Boolean,default=True)
    organisation = relationship(
        "Organisation",
        back_populates="region_links"
    )
    region = relationship("Region",back_populates="organisation_links")

class ProgrammingLanguageCode(Base):
    __tablename__ = "programming_language_code"

    language_id = Column(String, ForeignKey("languages.language_id"), primary_key=True)
    id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    code_snippet = Column(LargeBinary, nullable=False)
    description = Column(String, nullable=True)

    language = relationship("Languages")