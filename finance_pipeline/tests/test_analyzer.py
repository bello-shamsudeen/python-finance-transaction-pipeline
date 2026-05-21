# Import decorators module
from finance_pipeline.pipeline import decorators


def test_analyzer(analyze_txn):
    """
    Test if analyzer executes successfully.
    """

    # Apply runtime logger decorator
    analyzed_file = decorators.runtime_logger(
        analyze_txn
    )

    # Ensure analyzer runs successfully
    assert analyzed_file