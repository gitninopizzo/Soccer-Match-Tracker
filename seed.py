
from app import app
from tables import db, Team, Competition, Stadium

with app.app_context():

    teams = [
        ("Arsenal", "London", "England", 1886),
        ("Chelsea", "London", "England", 1905),
        ("Liverpool", "Liverpool", "England", 1892),
        ("Manchester City", "Manchester", "England", 1880),
        ("Manchester United", "Manchester", "England", 1878),
        ("Tottenham", "London", "England", 1882)
    ]

    for name, city, country, founded_year in teams:
        if not Team.query.filter_by(name=name).first():
            db.session.add(Team(
                name=name,
                city=city,
                country=country,
                founded_year=founded_year
            ))

    competitions = [
        ("Premier League", "England", "League", "2026-27"),
        ("FA Cup", "England", "Cup", "2026-27"),
        ("Carabao Cup", "England", "Cup", "2026-27"),
        ("Champions League", "Europe", "Cup", "2026-27")
    ]

    for name, country, competition_type, season in competitions:
        if not Competition.query.filter_by(
            name=name, season=season
        ).first():
            db.session.add(Competition(
                name=name,
                country=country,
                competition_type=competition_type,
                season=season
            ))

    stadiums = [
        ("Emirates Stadium", "London", "England", 60704),
        ("Stamford Bridge", "London", "England", 41798),
        ("Anfield", "Liverpool", "England", 61276),
        ("Etihad Stadium", "Manchester", "England", 61470),
        ("Old Trafford", "Manchester", "England", 75653),
        ("Tottenham Hotspur Stadium", "London", "England", 62850)
    ]

    for name, city, country, capacity in stadiums:
        if not Stadium.query.filter_by(name=name).first():
            db.session.add(Stadium(
                name=name,
                city=city,
                country=country,
                capacity=capacity
            ))

    db.session.commit()

    print("Sample data inserted successfully!")
    print(f"Teams: {Team.query.count()}")
    print(f"Competitions: {Competition.query.count()}")
    print(f"Stadiums: {Stadium.query.count()}")
