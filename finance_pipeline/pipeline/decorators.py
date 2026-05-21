# Import time module for measuring runtime
import time

# Import logging for runtime logs
import logging

# Import functools to preserve original function metadata
import functools

# Import json to load config.json
import json

# Import Path for file path handling
from pathlib import Path


def runtime_logger(func):
    """
    Decorator that measures and logs function runtime.
    """

    # Preserve original function metadata
    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        # Get current directory
        base_dir = Path(__file__).parent

        # Path to config.json
        config_path = base_dir / "config.json"

        # Load configuration settings
        with open(config_path) as config_file:
            loaded_config = json.load(config_file)

        # Runtime log file path
        runtime_log = base_dir / loaded_config["file_paths"]['runtime_logger']

        # Create/get logger instance
        logger = logging.getLogger("timer")

        # Prevent duplicate handlers
        if not logger.handlers:

            # Save logs into file
            handler = logging.FileHandler(runtime_log)

            # Define log message format
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )

            # Attach formatter to handler
            handler.setFormatter(formatter)

            # Add file handler to logger
            logger.addHandler(handler)

            # Set logging level
            logger.setLevel(logging.INFO)

            # Display logs in terminal
            logger.addHandler(logging.StreamHandler())

            # Stop logs from propagating to root logger
            logger.propagate = False

        # Log function start
        logger.info(f"Running {func.__name__}.........")

        # Record start time
        start_time = time.perf_counter()

        # Execute wrapped function
        result = func(*args, **kwargs)

        # Calculate runtime duration
        end_time = time.perf_counter() - start_time

        # Log execution time
        logger.info(
            f"{func.__name__} finished in {end_time:.6f} seconds.\n"
        )

        # Return original function result
        return result

    # Return wrapped function
    return wrapper