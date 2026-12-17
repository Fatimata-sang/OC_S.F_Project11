import pytest
import server


@pytest.fixture
def setup_booking(monkeypatch):
    # Préparer une compétition avec 10 places
    competitions = [
        {
            "name": "Spring Festival",
            "date": "2026-12-20",
            "numberOfPlaces": 10
        }
    ]

    # Préparer un club avec 13 points
    clubs = [
        {
            "name": "Simply Lift",
            "email": "john@simplylift.co",
            "points": 13
        }
    ]

    # Remplacer les données de l'application
    monkeypatch.setattr(server, "competitions", competitions)
    monkeypatch.setattr(server, "clubs", clubs)

    server.app.config["TESTING"] = True

    return server.app.test_client(), competitions, clubs


def test_booking_with_available_places(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": 5
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 5


def test_booking_exceeding_available_places(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": 12
    })

    assert competitions[0]["numberOfPlaces"] == 10
    assert b"Not enough places available" in response.data


def test_booking_exactly_available_places(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": 10
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 0


def test_booking_cannot_exceed_12_places(setup_booking):
    client, competitions, clubs = setup_booking

    competitions[0]["numberOfPlaces"] = 20

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": 13
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 20
    assert clubs[0]["points"] == 13


def test_booking_cannot_exceed_club_points(setup_booking):
    client, competitions, clubs = setup_booking

    competitions[0]["numberOfPlaces"] = 20
    clubs[0]["points"] = 8

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": 9
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 20
    assert clubs[0]["points"] == 8


def test_booking_deducts_club_points(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": 5
    })

    assert response.status_code == 200
    assert clubs[0]["points"] == 8
    assert competitions[0]["numberOfPlaces"] == 5

    # Vérifier que les points actualisés sont affichés
    assert b"Points available: 8" in response.data


def test_booking_rejects_zero_places(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": 0
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13
    assert b"at least one place" in response.data


def test_booking_rejects_negative_places(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": -3
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13
    assert b"You must book at least one place" in response.data


def test_booking_rejects_non_numeric_places(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": "abc"
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13


def test_booking_rejects_missing_places(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift"
    })

    assert response.status_code == 200
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13


def test_booking_rejects_unknown_club(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Unknown Club",
        "places": 3
    })

    assert response.status_code == 302
    assert response.location.endswith("/")
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13


def test_booking_rejects_unknown_competition(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Unknown Competition",
        "club": "Simply Lift",
        "places": 3
    })

    assert response.status_code == 302
    assert response.location.endswith("/")
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13


def test_booking_rejects_missing_club(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "places": 3
    })

    assert response.status_code == 302
    assert response.location.endswith("/")
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13


def test_show_summary_rejects_unknown_email(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post(
        "/showSummary",
        data={"email": "unknown@example.com"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Club not found. Please check your email address." in response.data


def test_show_summary_rejects_missing_email(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.post("/showSummary", data={})

    assert response.status_code == 302
    assert response.location.endswith("/")


def test_book_rejects_unknown_club(setup_booking):
        client, competitions, clubs = setup_booking

        response = client.get(
            "/book/Spring Festival/Unknown Club"
        )

        assert response.status_code == 302
        assert response.location.endswith("/")
        assert competitions[0]["numberOfPlaces"] == 10
        assert clubs[0]["points"] == 13


def test_points_page_is_public(setup_booking):
    client, competitions, clubs = setup_booking

    response = client.get("/points")

    assert response.status_code == 200
    assert b"Club Leaderboard" in response.data
    assert b"Simply Lift" in response.data


def test_points_page_displays_clubs_in_descending_order(setup_booking):
    client, competitions, clubs = setup_booking

    clubs.extend([
        {
            "name": "Iron Temple",
            "email": "admin@irontemple.com",
            "points": 4
        },
        {
            "name": "She Lifts",
            "email": "kate@shelifts.co.uk",
            "points": 12
        }
    ])

    response = client.get("/points")

    assert response.status_code == 200

    content = response.data.decode("utf-8")

    simply_lift_position = content.index("Simply Lift")
    she_lifts_position = content.index("She Lifts")
    iron_temple_position = content.index("Iron Temple")

    assert simply_lift_position < she_lifts_position
    assert she_lifts_position < iron_temple_position


def test_book_rejects_past_competition(setup_booking):
    client, competitions, clubs = setup_booking

    competitions[0]["date"] = "2020-03-27 10:00:00"

    response = client.get("/book/Spring Festival/Simply Lift")

    assert response.status_code == 200
    assert b"past competition" in response.data.lower()


def test_purchase_rejects_past_competition(setup_booking):
    client, competitions, clubs = setup_booking

    competitions[0]["date"] = "2020-03-27 10:00:00"

    response = client.post("/purchasePlaces", data={
        "competition": "Spring Festival",
        "club": "Simply Lift",
        "places": "2"
    })

    assert response.status_code == 200
    assert b"past competition" in response.data.lower()
    assert competitions[0]["numberOfPlaces"] == 10
    assert clubs[0]["points"] == 13