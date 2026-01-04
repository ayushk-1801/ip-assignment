from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy.dialects.mysql import LONGTEXT

DATABASE_URL = "mysql+mysqlconnector://user:password@localhost:3306/assignment_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    price = Column(Float)
    rating = Column(Integer, index=True)
    availability = Column(String(50))
    category = Column(String(100), index=True)
    url = Column(String(255), unique=True)

class BookPrediction(Base):
    __tablename__ = "book_predictions"
    id = Column(Integer, primary_key=True, autoincrement=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    actual_price = Column(Float)
    predicted_category = Column(String(50))
    confidence_score = Column(Float)


class Biomarker(Base):
    __tablename__ = "biomarkers"
    geo_id = Column(String(50), primary_key=True)
    experiment_type = Column(String(255), index=True)
    citations = relationship(
        "GEOCitation", backref="biomarker", cascade="all, delete-orphan")
    platforms = relationship(
        "GEOPlatform", backref="biomarker", cascade="all, delete-orphan")
    samples = relationship("GEOSample", backref="biomarker",
                           cascade="all, delete-orphan")


class GEOCitation(Base):
    __tablename__ = "geo_citations"
    id = Column(Integer, primary_key=True, autoincrement=True)
    geo_id = Column(String(50), ForeignKey(
        "biomarkers.geo_id"), nullable=False)
    pmid = Column(String(50), index=True)


class GEOPlatform(Base):
    __tablename__ = "geo_platforms"
    id = Column(Integer, primary_key=True, autoincrement=True)
    geo_id = Column(String(50), ForeignKey(
        "biomarkers.geo_id"), nullable=False)
    platform_accession = Column(String(50), index=True)
    platform_title = Column(LONGTEXT)


class GEOSample(Base):
    __tablename__ = "geo_samples"
    id = Column(Integer, primary_key=True, autoincrement=True)
    geo_id = Column(String(50), ForeignKey(
        "biomarkers.geo_id"), nullable=False)
    sample_accession = Column(String(50), index=True)
    sample_title = Column(LONGTEXT)


if __name__ == "__main__":
    print("Creating tables in MySQL...")
    Base.metadata.create_all(engine)
    print("Tables created successfully!")
