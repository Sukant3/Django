Parking Management API

A Django REST Framework (DRF) based Parking Management System that provides APIs for managing parking slots, vehicles, and reservations.

The project implements JWT Authentication for secure access and supports filtering, searching, and ordering of data using DjangoFilterBackend, SearchFilter, and OrderingFilter.
________________________________________________________________________________________________________________________

🔑 Features

User Authentication with JWT (JSON Web Token).

CRUD APIs for managing parking slots, bookings, and users.

Filtering on all model fields (filterset_fields='__all__').

Search functionality (example: search parking slot by exact slot number).

Ordering results on any field.

Well-structured Django app with urls, views, and serializers.

_________________________________________________________________________________________________________________________________

⚙️ Tech Stack

Backend: Django, Django REST Framework

Authentication: JWT (djangorestframework-simplejwt)

Database: SQLite 

Filtering: django-filter
___________________________________________________________________________________________________________________

🔑 SetUp 

Apply migrations:

python manage.py migrate

Create superuser (admin):

python manage.py createsuperuser

Run the server:

python manage.py runserver

_________________________________________________________________________

📈 Performance Highlight

JWT Authetication using simple-jwt django_rest_framework.

Search functionality.
________________________________________________________________

🔥 Contribution

Contributions are welcome! 🚀 If you’d like to add any functionality, feel free to fork and improve.