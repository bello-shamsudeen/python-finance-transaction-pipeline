# Import cleaner module
from finance_pipeline.pipeline import cleaner


def test_cleaner(loader_txn):
    """
    Test if invalid transactions are removed correctly.
    """

    # Empty list for valid transactions
    valid_txn_list = []

    # Clean transaction records
    clean_txns = cleaner.clean_transactions(
        loader_txn,
        valid_txn_list
    )

    # Ensure cleaned transactions exist
    assert clean_txns


def test_formatter(cleaner_txn):
    """
    Test if transactions are properly formatted.
    """

    # Empty list for formatted transactions
    formatted_txn_list = []

    # Format cleaned transactions
    formatted_file = cleaner.format_transactions(
        cleaner_txn,
        formatted_txn_list
    )

    # Ensure formatted transactions exist
    assert formatted_file