import pytest
from selenium import webdriver
from api.habitica_api import HabiticaAPI


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture
def api():
    return HabiticaAPI()


@pytest.fixture
def temp_task_id(api: HabiticaAPI) -> str:
    response = api.create_task("Временная задача для автотеста")
    task_id = response.json()["data"]["id"]
    yield task_id
    api.delete_task(task_id)
