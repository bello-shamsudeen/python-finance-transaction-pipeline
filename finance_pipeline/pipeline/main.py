# Import json module for reading config file
import json

# Import logging module for error tracking
import logging

# Import Path for file path handling
from pathlib import Path

# Import project modules
from finance_pipeline.pipeline import loader, cleaner, analyzer

# Get current project directory
BASE_DIR = Path(__file__).parent

# Path to configuration file
CONFIG_PATH = BASE_DIR / "config.json"


def main():
    """
    Main pipeline execution function.
    """

    # Load configuration settings
    with open(CONFIG_PATH) as config_file:
        loaded_config = json.load(config_file)

    # Store cleaned transactions
    valid_txn_list = []

    # Store fully formatted transactions
    formatted_txn_list = []

    # Path to error log file
    error_logger = BASE_DIR / loaded_config["file_paths"]["error_logger"]

    # Configure logging settings
    logging.basicConfig(
        filename=error_logger,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO
    )

    # Load raw transactions
    loaded_txn = loader.load_transactions(loaded_config)

    # Remove invalid transactions
    valid_txn = cleaner.clean_transactions(
        loaded_txn,
        valid_txn_list
    )

    # Validate transaction formatting
    formatted_txn = cleaner.format_transactions(
        valid_txn,
        formatted_txn_list
    )

    # Analyze and generate report
    analyzer.analyze_transactions(
        loaded_txn,
        valid_txn,
        formatted_txn,
        loaded_config,
        BASE_DIR
    )


# Run program only if this file is executed directly
if __name__ == "__main__":
    main()