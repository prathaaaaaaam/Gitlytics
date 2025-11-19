from gitlytics import create_app
from gitlytics import db
from flask.cli import with_appcontext
import click

app = create_app()

@app.cli.command("init-db")
@with_appcontext
def init_db():
    db.create_all()
    click.echo("Database tables created.")

if __name__ == "__main__":
    app.run(debug=True)
