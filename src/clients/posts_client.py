import logging
import time
import requests

class PostsClient:
    """
    Client pentru endpoint-ul /posts.
    """
    
    def __init__(self, base_url: str, timeout: int = 10) -> None:
        self.endpoint = f"{base_url.rstrip('/')}/posts"
        self.timeout = timeout
        self.logger = logging.getLogger(__name__)

    def get_all(self) -> requests.Response:
       """
       GET /posts 
       """
       url = self.endpoint
       self.logger.info("Trimit request GET catre %s", url)
       start = time.time()
       resp = requests.get(url, timeout = self.timeout)
       duration = round(time.time() - start, 3)

       self.logger.info("Status primit: %s (durata: %ss)", resp.status_code, duration)
       return resp


    def create(self, post_data: dict) -> requests.Response:
        """
        POST /posts
        """
        url = self.endpoint
        self.logger.info("Trimit request POST catre %s", url)
        self.logger.info("Payload trimis: %s", post_data)

        start = time.time()
        resp = requests.post(url, json=post_data, timeout=self.timeout)
        duration = round(time.time() - start, 3)

        self.logger.info("Status primit: %s (durata: %ss)", resp.status_code, duration)
        return resp