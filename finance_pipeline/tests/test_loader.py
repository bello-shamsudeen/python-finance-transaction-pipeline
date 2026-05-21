# Import loader module
import finance_pipeline.pipeline.loader as loader


def test_loader(config_file):
    """
    Test if transaction data loads successfully.
    """

    # Load transaction records
    tested_loads = loader.load_transactions(config_file)

    # Ensure transactions were loaded
    assert tested_loads