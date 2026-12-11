
from flask import Flask, render_template, request, redirect, url_for, abort
from datetime import date
from sqlalchemy import event
from sqlalchemy.exc import SQLAlchemyError
from tables import db, Team, Competition, Stadium, Match, MatchResult

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///soccer.db"
app.config["SQLALCHEMY_ECHO"] = False

db.init_app(app)

with app.app_context():
    @event.listens_for(db.engine, "connect")
    def enable_foreign_keys(connection, connection_record):
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    db.create_all()


@app.route("/")
def home():
    matches = Match.query.order_by(Match.match_date.desc()).all()

    return render_template("matches.html", matches=matches)

@app.route("/add", methods=["GET", "POST"])
def add_match():

    if request.method == "POST":

        home_team_id = int(request.form["home_team"])
        away_team_id = int(request.form["away_team"])
        competition_id = int(request.form["competition"])
        stadium_id = int(request.form["stadium"])
        match_date = date.fromisoformat(request.form["match_date"])
        attendance_input = request.form["attendance"].strip()
        attendance = int(attendance_input) if attendance_input else None

        if home_team_id == away_team_id:
            return "Home and away teams cannot be the same.", 400

        if attendance is not None and attendance < 0:
            return "Attendance cannot be negative.", 400

        home_score_input = request.form["home_score"].strip()
        away_score_input = request.form["away_score"].strip()

        if bool(home_score_input) != bool(away_score_input):
            return "Enter both scores or leave both blank.", 400

        if home_score_input:
            home_score = int(home_score_input)
            away_score = int(away_score_input)

            if home_score < 0 or away_score < 0:
                return "Scores cannot be negative.", 400
        else:
            home_score = None
            away_score = None


        new_match = Match(
            home_team_id=home_team_id,
            away_team_id=away_team_id,
            competition_id=competition_id,
            stadium_id=stadium_id,
            match_date=match_date,
            attendance=attendance
        )

        try:
            db.session.add(new_match)

            db.session.flush()

            if home_score is not None and away_score is not None:
                new_result = MatchResult(
                    match_id=new_match.match_id,
                    home_score=home_score,
                    away_score=away_score,
                    result_status="Final"
                )
                db.session.add(new_result)

            db.session.commit()

        except SQLAlchemyError:
            db.session.rollback()
            return "Unable to add match. Transaction rolled back.", 500

        return redirect(url_for("home"))

    teams = Team.query.order_by(Team.name).all()
    competitions = Competition.query.order_by(Competition.name).all()
    stadiums = Stadium.query.order_by(Stadium.name).all()

    return render_template(
        "add_match.html",
        teams=teams,
        competitions=competitions,
        stadiums=stadiums
    )

@app.route("/edit/<int:match_id>", methods=["GET", "POST"])
def edit_match(match_id):
    match = db.get_or_404(Match, match_id)

    if request.method == "POST":
        home_team_id = int(request.form["home_team"])
        away_team_id = int(request.form["away_team"])
        competition_id = int(request.form["competition"])
        stadium_id = int(request.form["stadium"])
        match_date = date.fromisoformat(request.form["match_date"])
        attendance_input = request.form["attendance"].strip()
        attendance = int(attendance_input) if attendance_input else None

        home_score = request.form["home_score"].strip()
        away_score = request.form["away_score"].strip()

        if home_team_id == away_team_id:
            return "Home and away teams cannot be the same.", 400

        if attendance is not None and attendance < 0:
            return "Attendance cannot be negative.", 400

        if bool(home_score) != bool(away_score):
            return "Enter both scores or leave both blank.", 400

        if home_score and away_score:
            home_score = int(home_score)
            away_score = int(away_score)

            if home_score < 0 or away_score < 0:
                return "Scores cannot be negative.", 400

        try:
            match.home_team_id = home_team_id
            match.away_team_id = away_team_id
            match.competition_id = competition_id
            match.stadium_id = stadium_id
            match.match_date = match_date
            match.attendance = attendance

            if home_score != "" and away_score != "":
                if match.result:
                    match.result.home_score = home_score
                    match.result.away_score = away_score
                else:
                    db.session.add(MatchResult(
                        match_id=match.match_id,
                        home_score=home_score,
                        away_score=away_score,
                        result_status="Final"
                    ))

            elif match.result:
                db.session.delete(match.result)

            db.session.commit()

        except SQLAlchemyError:
            db.session.rollback()
            return "Unable to edit match. Transaction rolled back.", 500
        return redirect(url_for("home"))

    teams = Team.query.order_by(Team.name).all()
    competitions = Competition.query.order_by(Competition.name).all()
    stadiums = Stadium.query.order_by(Stadium.name).all()

    return render_template(
        "edit_match.html",
        match=match,
        teams=teams,
        competitions=competitions,
        stadiums=stadiums
    )

@app.route("/delete/<int:match_id>", methods=["POST"])
def delete_match(match_id):
    match = db.get_or_404(Match, match_id)

    try:
        if match.result:
            db.session.delete(match.result)

        db.session.delete(match)
        db.session.commit()

    except SQLAlchemyError:
        db.session.rollback()
        return "Unable to delete match. Transaction rolled back.", 500

    return redirect(url_for("home"))

@app.route("/reports")
def reports():
    teams = Team.query.order_by(Team.name).all()
    competitions = Competition.query.order_by(Competition.name).all()
    stadiums = Stadium.query.order_by(Stadium.name).all()

    team_id = request.args.get("team", type=int)
    competition_id = request.args.get("competition", type=int)
    stadium_id = request.args.get("stadium", type=int)
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")

    query = Match.query

    if team_id:
        query = query.filter(
            (Match.home_team_id == team_id) |
            (Match.away_team_id == team_id)
        )

    if competition_id:
        query = query.filter(
            Match.competition_id == competition_id
        )

    if stadium_id:
        query = query.filter(
            Match.stadium_id == stadium_id
        )

    if start_date:
        query = query.filter(
            Match.match_date >= date.fromisoformat(start_date)
        )

    if end_date:
        query = query.filter(
            Match.match_date <= date.fromisoformat(end_date)
        )

    matches = query.order_by(Match.match_date.desc()).all()

    total_matches = len(matches)

    attendance_values = [
        match.attendance
        for match in matches
        if match.attendance is not None
    ]

    average_attendance = (
        sum(attendance_values) / len(attendance_values)
        if attendance_values else None
    )


    completed_matches = [
        match for match in matches if match.result
    ]

    total_goals = sum(
        match.result.home_score + match.result.away_score
        for match in completed_matches
    )

    average_goals = (
        total_goals / len(completed_matches)
        if completed_matches else 0
    )

    return render_template(
        "reports.html",
        matches=matches,
        teams=teams,
        competitions=competitions,
        stadiums=stadiums,
        total_matches=total_matches,
        average_attendance=average_attendance,
        average_goals=average_goals,
        selected_team=team_id,
        selected_competition=competition_id,
        selected_stadium=stadium_id,
        start_date=start_date,
        end_date=end_date
    )

if __name__ == "__main__":
    app.run(debug=True)
