# Importing libraries into projects.
from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base

# Creating a variable that will contain the database.
db = create_engine("sqlite:///Banco Florest/db/banco-dados-cliente.db")

# Create a 'Session' variable with a bind parameter that will receive db variable.
Session = sessionmaker(bind=db)
# Now we create a 'session' varible that will be used to change the database.
session = Session()

# Creating the table.
Base = declarative_base()

# Crating a class to receive user data.
class User(Base):
# Now we assing a name to the table.
    __tablename__ = 'users'

    # Now let's create the varibles to receive user date.
    id = Column('id', Integer, primary_key=True, autoincrement=True)
    name = Column('name', String)
    email = Column('email', String)
    password = Column('password', String)
    pix = Column('pix', String)
    active = Column('active', Boolean)

    # We created a function to receive user date
    def __init__(self, name, email, password, pix, active=True):
        self.name = name
        self.email = email
        self.password = password
        self.pix = pix
        self.active = active
    
class deposit(Base):
    __tablename__ = 'deposits'
# User information
    id = Column('id', Integer, primary_key=True, autoincrement=True)
    user_deposit = Column( 'user_deposit', Integer)
    date_hours = Column('date_hours', ForeignKey('users.id'))
    pix_user = Column('pix_user', ForeignKey('users.id'))

    def __init__(self, user_deposit, date_hours, pix_user):
        self.user_deposit = user_deposit
        self.date_hours = date_hours
        self.pix_user = pix_user
class balance(Base):
    __tablename__ = 'balances'
    id = Column('id', Integer, primary_key=True, autoincrement=True)
    total_balance = Column('total_balance', Integer)
    balance_update = Column('balance_update', ForeignKey('users.id'))
    email = Column('email', String)
        
    def __init__(self, total_balance, balance_update, email):
        self.total_balance = total_balance
        self.balance_update = balance_update
        self.email = email



Base.metadata.create_all(bind=db)

