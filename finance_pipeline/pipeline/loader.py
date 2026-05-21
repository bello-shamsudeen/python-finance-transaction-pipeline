# Import Path for handling file paths safely across operating systems
from pathlib import Path

# Import json module for reading JSON transaction files
import json


def load_transactions(loaded_config):
    """
    Load transaction data from the JSON file specified in config.json.
    """

    # Get the current directory where this file exists
    base_dir = Path(__file__).parent

    # Build the full path to the transaction data file
    data_file = base_dir / loaded_config["file_paths"]["input_data"]

    # Open the transaction file
    with open(data_file) as transactions:

        # Convert JSON data into Python list/dictionary format
        transactions_list = json.load(transactions)

        # Return loaded transaction records
        return transactions_list