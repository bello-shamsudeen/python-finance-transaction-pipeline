# Import logging module for recording errors and invalid transactions
import logging

# Import time module for validating date format
import time


def clean_transactions(loaded_txn, valid_txn_list):
    """
    Remove transactions with missing or empty required fields.
    """

    # Required transaction fields
    parameters = ["id", "date", "description", "amount", "type", "category"]

    # Loop through every transaction record
    for txn in loaded_txn:

        # Get transaction ID or use "Unknown" if missing
        txn_id = txn.get("id", "Unknown")

        # Assume transaction is valid initially
        is_valid = True

        # Find fields that are missing or contain None
        corrupt_rows = {
            value: txn.get(value)
            for value in parameters
            if value not in txn or txn.get(value) is None
        }

        # If invalid fields exist
        if corrupt_rows:

            # Convert missing field names into readable text
            missing_values = ", ".join(corrupt_rows.keys())

            # Log the invalid transaction information
            logging.info(
                f"\nError on {txn_id}, Empty/Absent Fields: {missing_values}\n"
            )

            # Mark transaction as invalid
            is_valid = False

        # Add valid transactions to clean list
        if is_valid:
            valid_txn_list.append(txn)

    # Return cleaned transaction list
    return valid_txn_list


def format_transactions(valid_txn, formatted_txn_list):
    """
    Validate transaction formatting:
    - Amount must be positive
    - Type must be debit or credit
    - Date must match YYYY-MM-DD format
    """

    # Loop through cleaned transactions
    for txn in valid_txn:

        # Get transaction ID
        txn_id = txn["id"]

        try:
            # Check if amount is greater than or equal to zero
            amount_format = float(txn["amount"]) >= 0

            # Ensure transaction type is valid
            type_format = txn["type"] in ["debit", "credit"]

            try:
                # Validate date format
                date_format = time.strptime(txn["date"], "%Y-%m-%d")

            except ValueError:
                # Skip transaction if date format is invalid
                continue

            # If all validations pass
            if amount_format and type_format and date_format:

                # Store correctly formatted transaction
                formatted_txn_list.append(txn)

            else:
                # Log formatting issues
                logging.info(
                    f"\nError on {txn_id}, Wrong transaction format: {txn}\n"
                )

        # Catch critical formatting errors
        except (ValueError, KeyError, TypeError) as e:

            # Log critical exception details
            logging.info(
                f"\nError on {txn_id}, Critical Error Information: {e}\n"
            )

    # Return fully formatted transactions
    return formatted_txn_list