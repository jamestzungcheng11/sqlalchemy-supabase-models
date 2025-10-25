from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session

#TODO:criar configuracao com os banco de dados 
DATABASE_URL = "postgresql://postgres.vmajfirbivpnhnbderpj:j20000709@aws-1-us-east-1.pooler.supabase.com:6543/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)



Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer , primary_key=True, index=True)
    name = Column(String, nullable=False)
    last_name=Column(String, nullable=False)
    email=Column(String, unique=True, nullable=False)
    addresses=relationship("UserAddresses", back_populates="users")
    
class UserAddresses(Base):
    __tablename__ = "addresses"
    
    id = Column(Integer, primary_key=True,index=True)
    street= Column(String, nullable=False)
    zip_code=Column(String, nullable=False)
    user_id=Column(Integer, ForeignKey("users.id"))
    user=relationship("User",back_populates="addresses")
    
class School(Base):
    __tablename__ = "school"
    
    id= Column(Integer, primary_key=True, index=True)
    name=Column(String, nullable=False)
    cnpj=Column(String, unique=True, nullable=False)
    address=Column(String, nullable=False)
    students=relationship("Student",back_populates="school")
    
class Student(Base):
    __tablename__ ="student"
    
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, nullable=False)
    age=Column(Integer, nullable=False)
    registration=Column(Integer, unique=True, nullable=False)
    school_id=Column(Integer, ForeignKey("school.id"))
    school=relationship("School",back_populates="students")
    
    
    
Base.metadata.create_all(bind=engine)
