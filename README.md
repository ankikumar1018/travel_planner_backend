# Travel Planner

A scalable Django-based backend for a travel planning application. This project provides APIs and data models for managing users, destinations, trips, bookings, and itineraries. It is designed to handle large datasets efficiently using bulk operations and includes management commands for seeding and clearing the database.

## Features

- User, Trip, Destination, Booking, and Itinerary management
- Bulk data seeding for performance testing
- Management commands for database operations
- Docker support for easy setup

## Project Structure

```
travel_planner_backend/
├── manage.py
├── planner/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   ├── management/
│   │   └── commands/
│   │       ├── seed_data.py
│   │       └── clear_db.py
│   └── migrations/
├── travel_planner/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── requirements.txt
├── .gitignore
├── .dockerignore
├── Dockerfile
└── docker-compose.yml
```

## Getting Started

### 1. Clone the Repository

```sh
git clone <your-repo-url>
cd travel_planner_backend
```

### 2. Install Dependencies

It is recommended to use a virtual environment:

```sh
python -m venv venv
venv\Scripts\activate  # On Windows
# Or
source venv/bin/activate  # On Linux/Mac

pip install -r requirements.txt
```

### 3. Apply Migrations

```sh
python manage.py migrate
```

### 4. Run the Development Server

```sh
python manage.py runserver
```

### 5. Seed the Database

Populate the database with large amounts of fake data for testing:

```sh
python manage.py seed_data
```

### 6. Clear the Database

Remove all seeded data (except superusers):

```sh
python manage.py clear_db
```

### 7. Docker Support

To run the project using Docker:

```sh
docker-compose up --build
```

## Management Commands

- **Seed Data:**  
  Populates the database with fake users, trips, destinations, bookings, and itineraries.
  ```sh
  python manage.py seed_data
  ```

- **Clear Database:**  
  Deletes all non-superuser data from the database.
  ```sh
  python manage.py clear_db
  ```

## License

This project is for educational and demonstration purposes.
