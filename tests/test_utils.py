from utils.config_loader import load_config, get_path
from utils.db_utils import split_statements


def test_config_has_all_layers():
    config = load_config()
    for layer in ["raw", "bronze", "silver", "gold"]:
        assert layer in config["paths"]


def test_get_path_is_full_path():
    assert get_path("bronze").endswith("data/bronze")


def test_split_statements():
    assert split_statements("SELECT 1; SELECT 2;") == ["SELECT 1", "SELECT 2"]
