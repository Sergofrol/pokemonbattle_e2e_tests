import pytest
from dotenv import load_dotenv

pytest_plugins = ["fixtures.fixtures_e2e"]

# @pytest.fixture(scope="session", autouse=True)
# def load_env():
#     load_dotenv()