from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate
from flask_cors import CORS
from models import db, Episode, Guest, Appearance
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)
db.init_app(app)
migrate = Migrate(app, db)


@app.route('/')
def index():
    return jsonify({"message": "Welcome to the Late Show API"})


# GET /episodes
@app.route('/episodes', methods=['GET'])
def get_episodes():
    episodes = Episode.query.all()
    episodes_list = [episode.to_dict(only=('id', 'date', 'number')) for episode in episodes]
    return jsonify(episodes_list), 200


# GET /episodes/<int:id>
@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode_by_id(id):
    episode = Episode.query.filter_by(id=id).first()
    
    if not episode:
        return jsonify({"error": "Episode not found"}), 404
    
    episode_dict = episode.to_dict(only=('id', 'date', 'number', 'appearances'))
    
    # Format appearances to include guest details
    if episode_dict.get('appearances'):
        for appearance in episode_dict['appearances']:
            # Remove circular references
            if 'episode' in appearance:
                del appearance['episode']
    
    return jsonify(episode_dict), 200


# GET /guests
@app.route('/guests', methods=['GET'])
def get_guests():
    guests = Guest.query.all()
    guests_list = [guest.to_dict(only=('id', 'name', 'occupation')) for guest in guests]
    return jsonify(guests_list), 200


# POST /appearances
@app.route('/appearances', methods=['POST'])
def create_appearance():
    data = request.get_json()
    
    try:
        # Validate required fields
        if not data:
            return jsonify({"errors": ["No data provided"]}), 400
        
        rating = data.get('rating')
        episode_id = data.get('episode_id')
        guest_id = data.get('guest_id')
        
        if rating is None or episode_id is None or guest_id is None:
            return jsonify({"errors": ["rating, episode_id, and guest_id are required"]}), 400
        
        # Check if episode and guest exist
        episode = Episode.query.get(episode_id)
        guest = Guest.query.get(guest_id)
        
        if not episode:
            return jsonify({"errors": ["Episode not found"]}), 404
        
        if not guest:
            return jsonify({"errors": ["Guest not found"]}), 404
        
        # Create new appearance
        new_appearance = Appearance(
            rating=rating,
            episode_id=episode_id,
            guest_id=guest_id
        )
        
        db.session.add(new_appearance)
        db.session.commit()
        
        # Return the created appearance with related data
        response_data = new_appearance.to_dict(only=(
            'id', 'rating', 'guest_id', 'episode_id', 'episode', 'guest'
        ))
        
        return jsonify(response_data), 201
        
    except ValueError as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400


# DELETE /episodes/<int:id> (Optional - from Postman collection)
@app.route('/episodes/<int:id>', methods=['DELETE'])
def delete_episode(id):
    episode = Episode.query.filter_by(id=id).first()
    
    if not episode:
        return jsonify({"error": "Episode not found"}), 404
    
    db.session.delete(episode)
    db.session.commit()
    
    return jsonify({}), 204


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("Database tables created!")
    app.run(port=5555, debug=True)