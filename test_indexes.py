from app import app
from tables import db
from sqlalchemy import text

queries = {
    "Team report": """
        SELECT * FROM matches
        WHERE home_team_id = 1 OR away_team_id = 1
        ORDER BY match_date DESC
    """,

    "Competition report": """
        SELECT * FROM matches
        WHERE competition_id = 1
        ORDER BY match_date DESC
    """,

    "Stadium report": """
        SELECT * FROM matches
        WHERE stadium_id = 1
        ORDER BY match_date DESC
    """,

    "Date range report": """
        SELECT * FROM matches
        WHERE match_date >= '2025-01-01'
        AND match_date <= '2025-12-31'
        ORDER BY match_date DESC
    """,

    "Homepage match listing": """
        SELECT * FROM matches
        ORDER BY match_date DESC
    """,

    "Stadium dropdown": """
        SELECT * FROM stadiums
        ORDER BY name
    """,

    "Team dropdown": """
        SELECT * FROM teams
        ORDER BY name
    """,

    "Competition dropdown": """
        SELECT * FROM competitions
        ORDER BY name
    """,

    "Match result lookup": """
        SELECT * FROM match_results
        WHERE match_id = 1
    """
}

with app.app_context():
    for name, query in queries.items():
        print(f"\n--- {name} ---")

        result = db.session.execute(
            text("EXPLAIN QUERY PLAN " + query)
        )

        for row in result:
            print(row[3])
