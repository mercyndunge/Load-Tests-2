from locust import HttpUser, task, between

class MyUserClass(HttpUser):
    wait_time = between(1, 2.5)

    @task
    def get_homepage(self):
        self.client.get("/")

    @task
    def post_form(self):
        self.client.post("/form", data={"field": "value"})