from app import app
from tables import db, Match, Stadium

with app.app_context():
    for model in [Match, Stadium]:
        for index in model.__table__.indexes:
            index.create(bind=db.engine, checkfirst=True)
            print(f"Index ready: {index.name}")

    print("All indexes are ready.")
