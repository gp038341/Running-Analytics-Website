
# StrideWiser | Running Training & Analytics Platform

## Overview

StrideWiser is a full-stack web application designed to help runners better understand their training through personalized data analytics and interactive visualizations.

The application allows users to import their Strava activity history through CSV files, store their activities in a relational database, and analyze training metrics such as weekly mileage, average running pace, and heart rate trends.

As a collegiate distance runner and computer science student, I developed this project to combine my interests in endurance training, data analytics, and full-stack software development.

## Features

- User registration, login, and logout
- Session-based user authentication
- Strava CSV activity imports
- CSV data validation and duplicate prevention
- Persistent, user-specific activity storage
- Historical activity viewing
- Weekly training summaries
- Interactive training visualizations
- Running distance, pace, and heart rate analytics

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic and data processing |
| Django | Web application framework |
| SQLite | Relational database |
| Django ORM | Database queries and data aggregation |
| HTML/CSS | Frontend structure and styling |
| JavaScript | Client-side functionality |
| Chart.js | Interactive data visualization |
| JSON | Backend-to-frontend data transfer |
| Git/GitHub | Version control |

## Application Architecture

StrideWiser follows Django's Model-View-Template (MVT) architecture.

- **Models:** Define database structures and relationships.
- **Views:** Handle HTTP requests, data processing, and analytics calculations.
- **Templates:** Generate dynamic, server-rendered HTML.
- **URL Configuration:** Routes incoming requests to the appropriate views.
- **JavaScript:** Processes chart data and generates interactive visualizations.

### Data Pipeline

```mermaid
flowchart TD
    A[Strava CSV Export] --> B[CSV Parsing and Validation]
    B --> C[SQLite Database]
    C --> D[Django ORM Queries]
    D --> E[Weekly Training Aggregation]
    E --> F[Django Templates]
    F --> G[JSON Serialization]
    G --> H[JavaScript]
    H --> I[Chart.js Visualizations]
```

## Technical Implementation

### User Authentication

The application integrates Django's built-in session-based authentication system. Users can create accounts, log in, and access their individual activity records.

Foreign key relationships associate imported activities with their respective users, allowing the application to retrieve and analyze user-specific data.

### CSV Data Processing

The CSV import pipeline processes activity exports from Strava using Python's built-in CSV library.

The import process includes:

- File size and format validation
- Required column validation
- Activity date parsing
- Database model validation
- Optional measurement handling
- Duplicate activity prevention
- Atomic database transactions

A composite database uniqueness constraint prevents duplicate activities from being stored for the same user and data source.

### Training Analytics

Django ORM queries and aggregation functions are used to transform individual activity records into meaningful training statistics.

Current analytics include:

- Total running distance
- Weekly running mileage
- Weekly run count
- Weekly average moving pace
- Average running heart rate
- Maximum recorded heart rate

Weekly moving pace is calculated using the total moving time divided by the total distance of eligible running activities.

### Data Visualization

The backend transforms aggregated training statistics into a chart-ready data structure.

Django's `json_script` template filter serializes the Python data into JSON. Client-side JavaScript parses the JSON and passes the resulting data to Chart.js.

The application currently provides three primary visualizations:

- Weekly distance bar chart
- Weekly average heart rate line chart
- Weekly average running pace line chart

Custom JavaScript callback functions format numerical pace values into a readable minutes-per-mile format.

## Project Structure

```text
Running-Analytics-Website/
├── README.md
└── resume_project/
    ├── StrideWiser/
    ├── home/
    ├── register/
    ├── dashboard/
    ├── upload/
    ├── activities/
    ├── analytics/
    │   ├── static/
    │   │   └── analytics/
    │   │       └── weekly-charts.js
    │   ├── templates/
    │   │   └── analytics.html
    │   ├── views.py
    │   └── urls.py
    └── manage.py
```

## Getting Started

### Prerequisites

- Python compatible with the installed Django version
- pip
- Git
- Internet connection for the Chart.js CDN

### Installation

1. Clone the repository.

```bash
git clone https://github.com/gp038341/Running-Analytics-Website.git
cd Running-Analytics-Website
```

2. Create a Python virtual environment.

```bash
python -m venv .venv
```

3. Activate the virtual environment.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

4. Install the required Python packages.

```bash
python -m pip install django django-crispy-forms crispy-bootstrap4
```

5. Navigate to the Django project directory and apply database migrations.

```bash
cd resume_project
python manage.py migrate
```

6. Start the development server.

```bash
python manage.py runserver
```

7. Open the application in your browser.

```text
http://127.0.0.1:8000/
```

## Usage

1. Create a user account.
2. Log in to StrideWiser.
3. Export your activity history from Strava.
4. Navigate to the Upload Data page.
5. Upload your activities CSV file.
6. View your imported activities.
7. Navigate to Training Analytics to explore your training statistics.

The importer accepts UTF-8 CSV files up to 5 MB and expects distance values in meters and time values in seconds.

## Future Development

Potential improvements include:

- Direct Strava API integration
- Garmin data integration
- Custom date-range filtering
- Training consistency analysis
- Aerobic efficiency analysis
- Personalized training insights
- Expanded health and performance analytics
- Automated testing
- Production deployment

## Project Objectives

This project was developed as part of an Advanced Web Applications course to gain practical experience in:

- Full-stack web application development
- Relational database design
- User authentication and authorization
- Backend data processing
- Database aggregation and analytics
- Frontend and backend communication
- Interactive data visualization
- Software architecture and maintainability

## Author

**Gabriel Pelkey**

Computer Science and Artificial Intelligence Student  
Minor in Full-Stack Development  
John Brown University

GitHub: https://github.com/gp038341
