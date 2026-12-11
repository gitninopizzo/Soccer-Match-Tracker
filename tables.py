
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint

db = SQLAlchemy()

class Team(db.Model):
    __tablename__ = "teams"

    team_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    city = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    founded_year = db.Column(db.Integer)

class Competition(db.Model):
    __tablename__ = "competitions"

    competition_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    competition_type = db.Column(db.String(30), nullable=False)
    season = db.Column(db.String(20), nullable=False)

    __table_args__ = (
        db.UniqueConstraint("name", "season", name="unique_competition_season"),
        CheckConstraint(
            "competition_type IN ('League', 'Cup')",
            name="valid_competition_type"
        ),
    )

class Stadium(db.Model):
    __tablename__ = "stadiums"

    stadium_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, index=True)
    city = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)

    __table_args__ = (
        CheckConstraint("capacity > 0", name="positive_capacity"),
    )

class Match(db.Model):
    __tablename__ = "matches"

    match_id = db.Column(db.Integer, primary_key=True)

    home_team_id = db.Column(
        db.Integer,
        db.ForeignKey("teams.team_id"),
        nullable=False
    )

    away_team_id = db.Column(
        db.Integer,
        db.ForeignKey("teams.team_id"),
        nullable=False
    )

    competition_id = db.Column(
        db.Integer,
        db.ForeignKey("competitions.competition_id"),
        nullable=False
    )

    stadium_id = db.Column(
        db.Integer,
        db.ForeignKey("stadiums.stadium_id"),
        nullable=False
    )

    match_date = db.Column(db.Date, nullable=False)
    attendance = db.Column(db.Integer, nullable=True)

    home_team = db.relationship("Team", foreign_keys=[home_team_id])
    away_team = db.relationship("Team", foreign_keys=[away_team_id])
    competition = db.relationship("Competition")
    stadium = db.relationship("Stadium")

    __table_args__ = (
        CheckConstraint(
            "home_team_id != away_team_id",
            name="different_teams"
        ),
        CheckConstraint(
            "attendance >= 0",
            name="nonnegative_attendance"
        ),
        db.Index("idx_matches_home_team", "home_team_id"),
        db.Index("idx_matches_away_team", "away_team_id"),
        db.Index("idx_matches_competition", "competition_id"),
        db.Index("idx_matches_stadium", "stadium_id"),
        db.Index("idx_matches_date", "match_date"),
    )

class MatchResult(db.Model):
    __tablename__ = "match_results"

    result_id = db.Column(db.Integer, primary_key=True)

    match_id = db.Column(
        db.Integer,
        db.ForeignKey("matches.match_id"),
        unique=True,
        nullable=False
    )

    home_score = db.Column(db.Integer, nullable=False)
    away_score = db.Column(db.Integer, nullable=False)
    result_status = db.Column(db.String(20), nullable=False, default="Final")

    match = db.relationship(
        "Match",
        backref=db.backref("result", uselist=False)
    )

    __table_args__ = (
        CheckConstraint(
            "home_score >= 0 AND away_score >= 0",
            name="nonnegative_scores"
        ),
        CheckConstraint(
            "result_status = 'Final'",
            name="valid_result_status"
        ),
    )
