
from app import app
from tables import db
from sqlalchemy import inspect

with app.app_context():
    inspector = inspect(db.engine)

    print("DATABASE TABLES:")
    for table in inspector.get_table_names():
        print(f"\n{table}")

        for column in inspector.get_columns(table):
            print(f"  {column['name']}: {column['type']}")

        for fk in inspector.get_foreign_keys(table):
            print(
                f"  FK: {fk['constrained_columns']} "
                f"-> {fk['referred_table']}"
            )
