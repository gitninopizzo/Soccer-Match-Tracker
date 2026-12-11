# Soccer Match Tracker - Purdue University CS348 F26 Semester Project

The Soccer Match Tracker application allows users to add, edit, delete, and view soccer matches. This includes information about teams, competitions, stadiums, scores, and attendance.

Users can also generate reports by filtering matches based on team, competition, stadium, and date range. These reports provide statistics such as total matches, average attendance, and average goals per completed match.

The idea is for users to have a better space to store game data and perform operations on it. In the long run, this can be scaled to fit many different sports and add in more from game statistics and total averages.

The application uses Python, Flask, SQLAlchemy, and SQLite for the backend, along with HTML, CSS, and Jinja2 templates for the frontend. The project incorporates relational database design, CRUD operations, database constraints, SQL injection protection, indexing, and transaction management.

# AI Usage

I used ChatGPT to assist me throughout the project.

## Tasks Assisted by AI

- Ideas for the database schema, relationships, and constraints.
- Developing and debugging Flask and SQLAlchemy code.
- Implementing CRUD operations and filtered reports.
- Ideas for HTML templates and CSS styling.
- Understanding and verifying SQL injection protection.
- Identifying appropriate database indexes based on queries.
- Transaction error handling and rollback.
- Developing testing scripts for index usage, transaction atomicity, and isolation levels.

## Verification and Review

I reviewed and integrated AI-assisted code into my application. I tested the application's functionality locally throughout the course of the project. This included adding, editing, and deleting matches. This also included the cases of optional scores and attendance. The filtered reports were tested to make sure they were accurate when changing match information as well.

I verified parameterized queries through SQLAlchemy logging and tested an attempted SQL injection. I used SQLite's EXPLAIN QUERY PLAN to confirm index usage. I also violated a database constraint on purpose to verify that a failed transaction rolled back without leaving a partially inserted match.

I verified that SQLite reported SERIALIZABLE isolation with read_uncommitted disabled.

## Technical References

- Flask application setup, routing, and form handling: https://flask.palletsprojects.com/en/stable/quickstart/
- Flask-SQLAlchemy database setup and CRUD operations: https://flask-sqlalchemy.palletsprojects.com/en/stable/quickstart/
- Jinja2 HTML templating: https://jinja.palletsprojects.com/en/stable/templates/
- SQLAlchemy database relationships: https://docs.sqlalchemy.org/en/20/orm/basic_relationships.html
- SQLAlchemy parameter binding: https://docs.sqlalchemy.org/en/20/tutorial/dbapi_transactions.html
- SQLAlchemy indexes: https://docs.sqlalchemy.org/en/20/core/constraints.html#indexes
- SQLAlchemy session and transaction management: https://docs.sqlalchemy.org/en/20/orm/session_basics.html
- SQLite query planning: https://www.sqlite.org/queryplanner.html
- SQLite EXPLAIN QUERY PLAN: https://www.sqlite.org/eqp.html
- SQLite isolation: https://www.sqlite.org/isolation.html