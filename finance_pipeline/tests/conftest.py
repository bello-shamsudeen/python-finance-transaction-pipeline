# Import json module for reading config.json
import json

# Import Path for handling file paths
from pathlib import Path

# Import pytest for creating reusable fixtures
import pytest

# Import project modules
from finance_pipeline.pipeline import loader, cleaner, analyzer


@pytest.fixture
def config_file():
    """
    Load configuration file once for all tests.
    """

    # Path to config.json
    config_path = (
        Path(__file__).parent.parent
        / "finance_pipeline"
        / "pipeline"
        / "config.json"
    )

    # Open and load config file
    with open(config_path) as data:
        loaded_config = json.load(data)

        # Return config dictionary
        return loaded_config


@pytest.fixture
def loader_txn(config_file):
    """
    Load transaction data using loader.py.
    """

    # Load transactions from JSON file
    loaded_file = loader.load_transactions(config_file)

    # Return loaded transactions
    return loaded_file


@pytest.fixture
def cleaner_txn(loader_txn):
    """
    Clean loaded transaction data.
    """

    # Remove invalid transactions
    cleaned_file = cleaner.clean_transactions(loader_txn, [])

    # Return cleaned transactions
    return cleaned_file


@pytest.fixture
def format_txn(cleaner_txn):
    """
    Validate and format cleaned transactions.
    """

    # Format valid transactions
    formatted_file = cleaner.format_transactions(cleaner_txn, [])

    # Return formatted transactions
    return formatted_file


@pytest.fixture
def analyze_txn(loader_txn, cleaner_txn, format_txn, config_file):
    """
    Run transaction analysis.
    """

    # Create test directory path
    test_dir = Path(__file__).parent

    # Analyze transaction data
    analyzed_file = analyzer.analyze_transactions(
        loader_txn,
        cleaner_txn,
        format_txn,
        config_file,
        test_dir
    )

    # Return analyzed data
    return analyzed_file


@pytest.fixture
def decorator_tester_func():
    """
    Fixture used for testing decorators.
    """

    # Create list of squared numbers
    power_num_list = [num ** 2 for num in range(10)]

    # Return generated list
    return power_num_list