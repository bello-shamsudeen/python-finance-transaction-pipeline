# Import time module for report timestamps
import time

# Import Path for file path handling
from pathlib import Path

# Import custom decorators module
from finance_pipeline.pipeline import decorators


@decorators.runtime_logger
def analyze_transactions(
        loaded_txn,
        valid_txn,
        formatted_txn,
        loaded_config,
        base_dir=None
):
    """
    Analyze cleaned transaction data and generate reports.
    """

    # Use current directory if base_dir is not provided
    if base_dir is None:
        base_dir = Path(__file__).parent

    # Create list of all credit transaction amounts
    credit_list = [
        float(row["amount"])
        for row in formatted_txn
        if row["type"] == "credit"
    ]

    # Create list of all debit transaction amounts
    debit_list = [
        float(row["amount"])
        for row in formatted_txn
        if row["type"] == "debit"
    ]

    # Calculate total credit amount
    total_credit = sum(credit_list)

    # Calculate total debit amount
    total_debit = sum(debit_list)

    # Highest credit transaction
    max_credit = max(credit_list, default=0.0)

    # Highest debit transaction
    max_debit = max(debit_list, default=0.0)

    # Lowest credit transaction
    min_credit = min(credit_list, default=0.0)

    # Lowest debit transaction
    min_debit = min(debit_list, default=0.0)

    # High-value transaction threshold from config
    high_value_threshold = (
        loaded_config["pipeline_settings"]["high_value_threshold"]
    )

    # Path to generated report file
    text_report = (
        base_dir / loaded_config["file_paths"]["text_report"]
    )

    # Load category keyword mappings
    income_category = loaded_config["category_mapping"]["Income"]
    utilities_category = loaded_config["category_mapping"]["Housing & Utilities"]
    essentials_category = loaded_config["category_mapping"]["Groceries & Essentials"]
    transportation_category = loaded_config["category_mapping"]["Transportation"]
    lifestyle_category = loaded_config["category_mapping"]["Lifestyle & Entertainment"]
    investments_category = loaded_config["category_mapping"]["Investments & Tech"]

    # Combine all category keywords into one set
    all_keywords = set(
        keyword
        for category in [
            income_category,
            utilities_category,
            essentials_category,
            transportation_category,
            lifestyle_category,
            investments_category
        ]
        for keyword in category
    )

    # Categorize income transactions
    income_category_list = [
        txn for txn in formatted_txn
        if any(
            keyword.lower() in txn["description"].lower()
            for keyword in income_category
        )
    ]

    # Categorize utilities transactions
    utilities_category_list = [
        txn for txn in formatted_txn
        if any(
            keyword.lower() in txn["description"].lower()
            for keyword in utilities_category
        )
    ]

    # Categorize essential spending
    essentials_category_list = [
        txn for txn in formatted_txn
        if any(
            keyword.lower() in txn["description"].lower()
            for keyword in essentials_category
        )
    ]

    # Categorize transportation spending
    transportation_category_list = [
        txn for txn in formatted_txn
        if any(
            keyword.lower() in txn["description"].lower()
            for keyword in transportation_category
        )
    ]

    # Categorize entertainment/lifestyle spending
    lifestyle_category_list = [
        txn for txn in formatted_txn
        if any(
            keyword.lower() in txn["description"].lower()
            for keyword in lifestyle_category
        )
    ]

    # Categorize investment/tech spending
    investments_category_list = [
        txn for txn in formatted_txn
        if any(
            keyword.lower() in txn["description"].lower()
            for keyword in investments_category
        )
    ]

    # Transactions that match no category
    default_category_list = [
        txn for txn in formatted_txn
        if not any(
            keyword.lower() in txn["description"].lower()
            for keyword in all_keywords
        )
    ]

    # List of all transaction amounts
    all_amounts = [
        float(txn["amount"])
        for txn in formatted_txn
    ]

    # Transactions above threshold
    high_value_threshold_list = [
        amount
        for amount in all_amounts
        if amount > float(high_value_threshold)
    ]

    # Open report file in append mode
    with open(text_report, "a") as tr:

        # Write report date
        tr.write(f"DATE: {time.strftime('%d/%m/%Y')}\n")

        # RAW TRANSACTION SECTION
        tr.write("============= RAW TRANSACTION DETAILS =============\n")
        tr.write(f"==> Total received transactions: {len(loaded_txn)}\n")
        tr.write(
            f"==> Total transactions with invalid fields: "
            f"{len(loaded_txn) - len(valid_txn)}\n"
        )
        tr.write(f"==> Remaining Transactions: {len(valid_txn)}\n")
        tr.write(
            f"==> Total transactions with incorrect formatting: "
            f"{len(valid_txn) - len(formatted_txn)}\n"
        )
        tr.write(
            f"==> Number Of Fully Valid Transactions: "
            f"{len(formatted_txn)}\n"
        )

        # CREDIT SECTION
        tr.write(f"\n============= CREDIT TRANSACTION DETAILS =============\n")
        tr.write(f"==> Total credit transfer: ${total_credit:.2f}\n")
        tr.write(f"==> Biggest credit transfer: ${max_credit:.2f}\n")
        tr.write(f"==> Smallest credit transfer: ${min_credit:.2f}\n")

        # DEBIT SECTION
        tr.write(f"\n============= DEBIT TRANSACTION DETAILS =============\n")
        tr.write(f"==> Total debit transfer: ${total_debit:.2f}\n")
        tr.write(f"==> Biggest debit transfer: ${max_debit:.2f}\n")
        tr.write(f"==> Smallest debit transfer: ${min_debit:.2f}\n")

        # CASH FLOW SECTION
        tr.write(f"\n============= CASH FLOW BREAKDOWN =============\n")
        tr.write(
            f"==> Total transfers above the High Value Threshold: "
            f"{len(high_value_threshold_list)}\n"
        )
        tr.write(
            f"==> Single Biggest Transfer: "
            f"${max(high_value_threshold_list, default=0.0):.2f}\n"
        )
        tr.write(
            f"==> Single Smallest Transfer: "
            f"${min(all_amounts, default=0.0):.2f}\n"
        )

        # CATEGORY ANALYSIS SECTION
        tr.write(f"\n============= SPENDING CATEGORIZATION =============\n")
        tr.write(
            f"==> Income Category: "
            f"{len(income_category_list)} successful transactions\n"
        )
        tr.write(
            f"==> Utilities Category: "
            f"{len(utilities_category_list)} successful transactions\n"
        )
        tr.write(
            f"==> Essentials Category: "
            f"{len(essentials_category_list)} successful transactions\n"
        )
        tr.write(
            f"==> Transportation Category: "
            f"{len(transportation_category_list)} successful transactions\n"
        )
        tr.write(
            f"==> Lifestyle Category: "
            f"{len(lifestyle_category_list)} successful transactions\n"
        )
        tr.write(
            f"==> Investments Category: "
            f"{len(investments_category_list)} successful transactions\n"
        )
        tr.write(
            f"==> Miscellaneous Category: "
            f"{len(default_category_list)} successful transactions\n\n"
        )