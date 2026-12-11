from app import app
from tables import db, Match, MatchResult
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from datetime import date

with app.app_context():

    print("--- Transaction Rollback Test ---")

    before = Match.query.count()
    print("Matches before transaction:", before)

    try:
        test_match = Match(
            home_team_id=1,
            away_team_id=2,
            competition_id=1,
            stadium_id=1,
            match_date=date.today(),
            attendance=50000
        )

        db.session.add(test_match)
        db.session.flush()

        print("Temporary match inserted:", test_match.match_id)

        invalid_result = MatchResult(
            match_id=test_match.match_id,
            home_score=-1,
            away_score=2,
            result_status="Final"
        )

        db.session.add(invalid_result)
        db.session.commit()

    except SQLAlchemyError:
        print("Database rejected the invalid score.")
        db.session.rollback()
        print("Transaction rolled back.")

    after = Match.query.count()
    print("Matches after transaction:", after)

    if before == after:
        print("PASS: No partial match insertion.")
    else:
        print("FAIL: Match count changed.")

    print("\n--- Isolation Level Test ---")

    with db.engine.connect() as connection:
        print("Isolation level:", connection.get_isolation_level())

        result = connection.execute(
            text("PRAGMA read_uncommitted")
        ).scalar()

        print("Read uncommitted:", result)