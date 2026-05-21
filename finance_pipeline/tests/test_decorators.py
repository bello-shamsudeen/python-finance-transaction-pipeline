# Import decorators module
from finance_pipeline.pipeline import decorators


def test_decorators(decorator_tester_func):
    """
    Test if runtime_logger decorator works properly.
    """

    # Apply decorator to fixture function/data
    decorated_func = decorators.runtime_logger(
        decorator_tester_func
    )

    # Ensure decorator returns a valid object
    assert decorated_func