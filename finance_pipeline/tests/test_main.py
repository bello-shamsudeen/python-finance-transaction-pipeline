# Import patch and mock_open for mocking files/functions
from unittest.mock import patch, mock_open

# Import main module
from finance_pipeline.pipeline import main

# Import Path for file handling
from pathlib import Path

# Import json for fake configuration setup
import json


def test_main_execution():
    """
    Test if the entire pipeline executes successfully.
    """

    # Fake configuration used for testing
    fake_config = {
        "file_paths": {
            "error_logger": "fake_error.log",
            "runtime_logger": "fake_runtime.log",
            "text_report": "fake_report.txt",
            "input_data": "data.json"
        },

        "pipeline_settings": {
            "high_value_threshold": "1000"
        },

        "category_mapping": {
            "Income": ["salary"],
            "Housing & Utilities": ["electric"],
            "Groceries & Essentials": ["food"],
            "Transportation": ["gas"],
            "Lifestyle & Entertainment": ["movie"],
            "Investments & Tech": ["stocks"]
        }
    }

    # Convert fake config dictionary into JSON string
    fake_config_json = json.dumps(fake_config)

    # Mock file opening operations
    with patch(
        "builtins.open",
        mock_open(read_data=fake_config_json)
    ) as mock_file:

        # Mock transaction loader
        with patch(
            "finance_pipeline.pipeline.loader.load_transactions"
        ) as loaded_mock:

            # Fake transaction data
            loaded_mock.return_value = [
                {
                    "id": "101",
                    "date": "2026-05-20",
                    "description": "salary payment",
                    "amount": "2500.00",
                    "type": "credit",
                    "category": "Income"
                }
            ]

            # Execute main pipeline
            main.main()

            # Expected generated report path
            expected_report_path = (
                Path(__file__).parent.parent
                / "finance_pipeline"
                / "pipeline"
                / "fake_report.txt"
            )

            # Ensure report file was opened correctly
            mock_file.assert_any_call(
                expected_report_path,
                "a"
            )