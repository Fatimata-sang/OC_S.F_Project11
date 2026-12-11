from locust import HttpUser, task, between


class GudlftNavigationUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def navigate(self):
        self.client.get("/", name="Accueil")
        self.client.get("/points", name="Classement")

        self.client.post(
            "/showSummary",
            data={"email": "john@simplylift.co"},
            name="Connexion club"
        )
