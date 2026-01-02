import logging
import time
import requests


class UsersClient:
    """
    Client pentru endpoint-ul /users.
    Se ocupa de construirea URL-urilor, trimiterea request-urilor, logare
    """

    def __init__(self, base_url: str, timeout: int = 10) -> None:
        self.endpoint = f"{base_url.rstrip('/')}/users"
        self.timeout = timeout
        # Logger specific acestui modul
        self.logger = logging.getLogger(__name__)

    def get_all(self) -> requests.Response:
        """
        GET /users - all users
        """
        url = self.endpoint
        self.logger.info("Trimit request GET catre %s", url)
        start = time.time()
        resp = requests.get(url, timeout=self.timeout)
        duration = round(time.time() - start, 3)

        self.logger.info("Status primit: %s (durata: %ss)", resp.status_code, duration)
        return resp

    def get_by_id(self, user_id: int) -> requests.Response:
        """
        GET /users/{id} - user details
        """
        url = f"{self.endpoint}/{user_id}"
        self.logger.info("Trimit request GET catre %s", url)
        start = time.time()
        resp = requests.get(url, timeout=self.timeout)
        duration = round(time.time() - start, 3)

        self.logger.info(
            "Status primit: %s pentru user_id=%s (durata: %ss)",
            resp.status_code,
            user_id,
            duration,
        )
        return resp

    def create_user(self, user_data: dict):
        """
        POST /users — JSONPlaceholder nu permite acest endpoint,
        deci vom valida exact codul de erooare
        """
        url = self.endpoint
        self.logger.info("Trimit request POST catre %s", url)
        self.logger.info("Payload trimis: %s", user_data)

        resp = requests.post(url, json=user_data, timeout=self.timeout)

        self.logger.info("Status primit: %s", resp.status_code)
        return resp
