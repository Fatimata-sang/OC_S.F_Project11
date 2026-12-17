# GÜDLFT – Competition Booking Application

## 1. Project Overview

GÜDLFT is a lightweight competition booking platform developed with Flask.

The application allows club secretaries to access their club information and book places in sports competitions using their available club points.

The project uses JSON files for data storage and Flask for the web application.

## 2. Technologies

- Python 3.10
- Flask 3.1.3
- HTML and Jinja2
- JSON
- pytest
- pytest-cov
- Locust

## 3. Project Structure

```text
python_Testing-master/
│
├── server.py
├── clubs.json
├── competitions.json
├── requirements.txt
├── locustfile.py
├── README.md
│
├── templates/
│   ├── index.html
│   ├── welcome.html
│   └── points.html
│
└── test/
    └── test_booking.py
```

## 4. Installation

### Prerequisites

- Python 3.10 or later
- Git
- pip

### Clone the repository

Clone the project repository from GitHub and navigate to the project directory.

### Create a virtual environment

On Windows PowerShell:

```powershell
python -m venv virtualenv
```

Activate it:

```powershell
.\virtualenv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## 5. Run the Application

Start the Flask application:

```powershell
python server.py
```

Open the application in your browser:

http://127.0.0.1:5000

## 6. Application Features

### Club secretary access

Club secretaries can enter their registered email address to access their club information.

### Competition bookings

The application allows clubs to book available competition places using their points.

Booking rules:
- A maximum of 12 places per booking.
- A club cannot book more places than the competition has available.
- A club cannot spend more points than it owns.
- Zero, negative, missing or non-numeric booking values are rejected.
- Unknown clubs and competitions are handled with error messages.
- Past competitions cannot be booked.

### Points management

Club points are automatically deducted after a successful booking.

### Public leaderboard

The public `/points` page displays clubs ranked by their available points.

No login is required to access the leaderboard.

## 7. Data Storage

The application uses JSON files instead of a database.

- `clubs.json`: stores club names, email addresses and points.
- `competitions.json`: stores competition names, dates and available places.

## 8. Automated Testing

The project uses pytest for automated tests and pytest-cov for code coverage.

Run all tests:

```powershell
python -m pytest -v
```

Run tests with coverage:

```powershell
python -m pytest --cov=server --cov-report=term-missing
```

### Latest QA test results

- Total tests: 20
- Passed: 20
- Failed: 0
- Code coverage: 93%
- Required minimum coverage: 60%

## 9. Performance Testing with Locust

Locust is used to test application performance.

Start the Flask application:

```powershell
python server.py
```

Open a second terminal, activate the virtual environment and run:

```powershell
python -m locust -f locustfile.py --host http://127.0.0.1:5000
```

Open the Locust interface:

http://localhost:8089

Configure the number of users and the spawn rate before starting the test.

### Latest observed performance results

- Users configured: 6
- Total requests: 12
- Failures: 0
- Average response time: 16.71 ms
- Median response time: 10 ms
- 95th percentile: 66 ms
- Maximum response time: 66 ms

Note: These measurements are based on a small sample and do not represent a sustained load test.

## 10. Git Branching Strategy

The project uses separate branches for bug fixes and new features.

Examples:

- `bug/descriptive-name`
- `feature/descriptive-name`
- `improvement/descriptive-name`

The `main` branch is the source of truth.

The `QA` branch consolidates changes for testing and review.

Changes should only be merged into `main` after approval.

## 11. QA Status

The current QA branch includes the implemented fixes and features.

Latest verification:
- 20 automated tests passed.
- 93% code coverage.
- No failures in the latest Locust run.

The project is prepared for QA review.

## 12. Author

GÜDLFT – Competition Booking Application  
QA project.

