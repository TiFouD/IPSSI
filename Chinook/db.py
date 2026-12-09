import sqlalchemy
import sqlalchemy.orm

DATABASE_URL = "mysql+pymysql://root:admin@127.0.0.1:3306/chinook?charset=utf8mb4"
engine = sqlalchemy.create_engine(DATABASE_URL, echo=False)
SessionLocal = sqlalchemy.orm.sessionmaker(bind=engine)

metadata = sqlalchemy.MetaData()
metadata.reflect(bind=engine)