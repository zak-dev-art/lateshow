from app import app
from models import db, Episode, Guest, Appearance
import csv

def seed_database():
    with app.app_context():
        print("Clearing existing data...")
        Appearance.query.delete()
        Guest.query.delete()
        Episode.query.delete()
        
        print("Seeding episodes...")
        episodes_data = [
            {"date": "1/11/99", "number": 1},
            {"date": "1/12/99", "number": 2},
            {"date": "1/13/99", "number": 3},
            {"date": "1/14/99", "number": 4},
            {"date": "1/15/99", "number": 5},
        ]
        
        episodes = []
        for ep_data in episodes_data:
            episode = Episode(**ep_data)
            episodes.append(episode)
            db.session.add(episode)
        
        print("Seeding guests...")
        guests_data = [
            {"name": "Michael J. Fox", "occupation": "actor"},
            {"name": "Sandra Bernhard", "occupation": "Comedian"},
            {"name": "Tracey Ullman", "occupation": "television actress"},
            {"name": "Gillian Anderson", "occupation": "actor"},
            {"name": "David Duchovny", "occupation": "actor"},
        ]
        
        guests = []
        for guest_data in guests_data:
            guest = Guest(**guest_data)
            guests.append(guest)
            db.session.add(guest)
        
        db.session.commit()
        
        print("Seeding appearances...")
        appearances_data = [
            {"rating": 4, "episode_id": 1, "guest_id": 1},
            {"rating": 5, "episode_id": 1, "guest_id": 2},
            {"rating": 3, "episode_id": 2, "guest_id": 3},
            {"rating": 5, "episode_id": 2, "guest_id": 4},
            {"rating": 4, "episode_id": 3, "guest_id": 5},
        ]
        
        for app_data in appearances_data:
            appearance = Appearance(**app_data)
            db.session.add(appearance)
        
        db.session.commit()
        print("Database seeded successfully!")


# Alternative: If you have a CSV file
def seed_from_csv(csv_file_path):
    with app.app_context():
        print("Clearing existing data...")
        Appearance.query.delete()
        Guest.query.delete()
        Episode.query.delete()
        db.session.commit()
        
        print(f"Reading from {csv_file_path}...")
        with open(csv_file_path, 'r') as file:
            csv_reader = csv.DictReader(file)
            
            episodes_dict = {}
            guests_dict = {}
            
            for row in csv_reader:
                # Create or get episode
                ep_key = (row['Show'], row['Year'])
                if ep_key not in episodes_dict:
                    episode = Episode(
                        date=f"{row['Show']}/{row['Year']}",
                        number=len(episodes_dict) + 1
                    )
                    db.session.add(episode)
                    db.session.flush()
                    episodes_dict[ep_key] = episode
                else:
                    episode = episodes_dict[ep_key]
                
                # Create or get guest
                guest_name = row.get('Raw_Guest_List', '').strip()
                if guest_name and guest_name not in guests_dict:
                    guest = Guest(
                        name=guest_name,
                        occupation=row.get('GoogleKnowlege_Occupation', 'Unknown')
                    )
                    db.session.add(guest)
                    db.session.flush()
                    guests_dict[guest_name] = guest
                else:
                    guest = guests_dict.get(guest_name)
                
                # Create appearance if we have both episode and guest
                if guest:
                    appearance = Appearance(
                        rating=3,  # Default rating
                        episode_id=episode.id,
                        guest_id=guest.id
                    )
                    db.session.add(appearance)
            
            db.session.commit()
            print("Database seeded successfully from CSV!")


if __name__ == '__main__':
    # Use this for simple seeding
    seed_database()
    
    # Or use this if you have a CSV file
    # seed_from_csv('path_to_your_csv_file.csv')