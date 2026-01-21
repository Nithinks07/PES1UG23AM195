# from locust import HttpUser, task, between

# class EventsUser(HttpUser):
#     wait_time = between(1, 2)

#     @task
#     def view_events(self):
#         self.client.get("/events?user=locust_user")

from locust import HttpUser, task, between

class EventsUser(HttpUser):
    host = "https://your-api-domain.com"   # SET BASE URL
    wait_time = between(0.5, 1.5)           # More realistic traffic

    def on_start(self):
        """Runs when a virtual user starts"""
        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "LocustLoadTest"
        }

    @task(3)  # higher weight = more frequent
    def view_events(self):
        with self.client.get(
            "/events",
            params={"user": "locust_user"},
            headers=self.headers,
            name="/events",
            catch_response=True
        ) as response:
            
            # Validate response
            if response.status_code != 200:
                response.failure(f"Status code: {response.status_code}")
            elif "events" not in response.text:
                response.failure("Invalid response body")
            else:
                response.success()

    @task(1)
    def health_check(self):
        self.client.get(
            "/health",
            headers=self.headers,
            name="/health"
        )
