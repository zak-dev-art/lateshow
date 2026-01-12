from app import app, db
from flask_migrate import Migrate, init, migrate, upgrade
import os

# Initialize Flask-Migrate
migrate_obj = Migrate(app, db)

def setup_database():
    """Initialize and set up the database"""
    with app.app_context():
        print("Creating all tables...")
        db.create_all()
        print("Database tables created successfully!")

if __name__ == '__main__':
    setup_database()