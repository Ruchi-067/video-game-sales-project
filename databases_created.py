
from sqlalchemy import create_engine, Column, Integer, String, Date, Float, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Game(Base):
    __tablename__ = "Games"
    GameID = Column(Integer, primary_key=True, autoincrement=True)
    Title = Column(String, nullable=False)
    Genre = Column(String)
    Developer = Column(String)
    ReleaseDate = Column(Date)

class Platform(Base):
    __tablename__ = "Platforms"
    PlatformID = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String, unique=True, nullable=False)

class Sales(Base):
    __tablename__ = "Sales"
    SalesID = Column(Integer, primary_key=True, autoincrement=True)
    GameID = Column(Integer, ForeignKey("Games.GameID"))
    Region = Column(String)
    UnitsSold = Column(Float)
    Revenue = Column(Float)

class Engagement(Base):
    __tablename__ = "Engagement"
    EngagementID = Column(Integer, primary_key=True, autoincrement=True)
    GameID = Column(Integer, ForeignKey("Games.GameID"))
    Plays = Column(Integer)
    Backlogs = Column(Integer)
    Wishlist = Column(Integer)
    AveragePlaytime = Column(Float)

# Create SQLite database
engine = create_engine('sqlite:///C:/Users/ruchi/OneDrive/Desktop/streamlit_app/videogames.db', echo=True)
Base.metadata.create_all(engine)
