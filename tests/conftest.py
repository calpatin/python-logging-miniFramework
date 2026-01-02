import json
import logging
from configparser import ConfigParser
from pathlib import Path

import pytest

from src.clients.posts_client import PostsClient
from src.clients.users_client import UsersClient


BASE_DIR = Path(__file__).resolve().parent.parent  # catalin_mini_framework
LOGS_DIR = BASE_DIR / "logs"


def configure_logging():
    logging.basicConfig(
        filename="logs/tests_api.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logging.getLogger().info("Sesiunea de teste a început.")

    """
    Configureaza logging-ul pentru intreaga sesiune de testare.

    - scrie logurile in logs/tests_api.log
    - format simplu: timp, nivel, nume logger, mesaj
    """
    # Ne asiguram ca exista folderul logs
    LOGS_DIR.mkdir(exist_ok=True)

    logger = logging.getLogger()   # root logger
    logger.setLevel(logging.INFO)

    # Adaugam un handler de fisier (NU folosim basicConfig)
    log_path = LOGS_DIR / "tests_api.log"
    file_handler = logging.FileHandler(str(log_path), mode="w", encoding="utf-8")
    file_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        "%Y-%m-%d %H:%M:%S",
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    logger.info("Sesiunea de teste a inceput.")


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    """
    Ruleaza automat o singura data pe sesiune.
    """
    configure_logging()
    yield
    logging.getLogger().info("Sesiunea de testare API s-a incheiat.")


@pytest.fixture(scope="session")
def cfg():
    """
    Citeste configurarea globala din config.ini.
    """
    parser = ConfigParser()
    parser.read(BASE_DIR / "config" / "config.ini")

    return {
        "base_url": parser["DEFAULT"]["base_url"],
        "timeout": parser.getint("DEFAULT", "timeout"),
    }


@pytest.fixture(scope="session")
def users_client(cfg):
    """
    Returneaza un UsersClient configurat cu base_url si timeout.
    """
    return UsersClient(cfg["base_url"], cfg["timeout"])


@pytest.fixture(scope="session")
def posts_client(cfg):
    """
    Returneaza un PostsClient configurat cu base_url si timeout.
    """
    return PostsClient(cfg["base_url"], cfg["timeout"])


@pytest.fixture(scope="session")
def payloads():
    """
    Citeste payload-urile din data/payloads.json.
    """
    with open(BASE_DIR / "data" / "payloads.json", "r", encoding="utf-8") as f:
        return json.load(f)
