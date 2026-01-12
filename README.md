# Late Show API

A Flask REST API for managing episodes, guests, and appearances on a late-night talk show.

## Table of Contents

- [Features](#features)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Database Schema](#database-schema)
- [API Endpoints](#api-endpoints)
- [Testing with Postman](#testing-with-postman)
- [Project Structure](#project-structure)

## Features

- Manage episodes of a late-night talk show
- Track guests and their appearances
- Rate guest appearances (1-5 stars)
- RESTful API with full CRUD operations
- Data validation and error handling
- Relationship management between episodes, guests, and appearances

## Technologies Used

- **Flask** - Python web framework
- **SQLAlchemy** - ORM for database operations
- **Flask-Migrate** - Database migrations
- **Flask-CORS** - Cross-origin resource sharing
- **SQLite** - Database (development)
- **PostgreSQL** - Database (production ready)

## Installation

### Prerequisites

- Python 3.8+
- pip
- virtualenv (recommended)

### Setup Steps

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd lateshow-yourname
```

2. **Create and activate virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up the database**

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

5. **Seed the database**

```bash
python seed.py
```

6. **Run the application**

```bash
python app.py
```

The API will be available at `http://localhost:5555`

## Database Schema

### Episode
- `id` (Integer, Primary Key)
- `date` (String)
- `number` (Integer)

### Guest
- `id` (Integer, Primary Key)
- `name` (String)
- `occupation` (String)

### Appearance (Join Table)
- `id` (Integer, Primary Key)
- `rating` (Integer, 1-5)
- `episode_id` (Foreign Key → Episode)
- `guest_id` (Foreign Key → Guest)

### Relationships
- An Episode has many Guests through Appearance
- A Guest has many Episodes through Appearance
- An Appearance belongs to an Episode and a Guest

## API Endpoints

### Get All Episodes

```http
GET /episodes
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "date": "1/11/99",
    "number": 1
  }
]
```

### Get Single Episode

```http
GET /episodes/:id
```

**Response (200 OK):**
```json
{
  "id": 1,
  "date": "1/11/99",
  "number": 1,
  "appearances": [
    {
      "id": 1,
      "rating": 4,
      "episode_id": 1,
      "guest_id": 1,
      "guest": {
        "id": 1,
        "name": "Michael J. Fox",
        "occupation": "actor"
      }
    }
  ]
}
```

**Response (404 Not Found):**
```json
{
  "error": "Episode not found"
}
```

### Get All Guests

```http
GET /guests
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Michael J. Fox",
    "occupation": "actor"
  }
]
```

### Create Appearance

```http
POST /appearances
Content-Type: application/json
```

**Request Body:**
```json
{
  "rating": 5,
  "episode_id": 2,
  "guest_id": 3
}
```

**Response (201 Created):**
```json
{
  "id": 162,
  "rating": 5,
  "guest_id": 3,
  "episode_id": 2,
  "episode": {
    "id": 2,
    "date": "1/12/99",
    "number": 2
  },
  "guest": {
    "id": 3,
    "name": "Tracey Ullman",
    "occupation": "television actress"
  }
}
```

**Response (400 Bad Request):**
```json
{
  "errors": ["Rating must be between 1 and 5 (inclusive)"]
}
```

### Delete Episode (Optional)

```http
DELETE /episodes/:id
```

**Response (204 No Content)**

## Testing with Postman

1. Import the provided Postman collection: `challenge-4-lateshow.postman_collection.json`
2. Ensure the API is running on `http://localhost:5555`
3. Test each endpoint using the collection

## Project Structure

```
lateshow-yourname/
├── app.py                 # Main application file
├── models.py              # Database models
├── config.py              # Configuration settings
├── seed.py                # Database seeding script
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── instance/
│   └── app.db            # SQLite database
└── migrations/           # Database migrations
```

## Validations

### Appearance Model
- `rating` must be between 1 and 5 (inclusive)

## Error Handling

The API returns appropriate HTTP status codes:
- `200 OK` - Successful GET requests
- `201 Created` - Successful POST requests
- `204 No Content` - Successful DELETE requests
- `400 Bad Request` - Validation errors
- `404 Not Found` - Resource not found

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Author

Your Name - [Your GitHub Profile](https://github.com/yourusername)

## Acknowledgments

- Challenge provided by Moringa School
- Inspired by late-night talk show formats