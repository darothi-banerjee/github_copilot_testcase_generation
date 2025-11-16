"""
Script to convert UAT test cases from JSON to Excel, with each test step as a separate row.
For each test case, only the first step row contains the test case metadata; subsequent steps have blanks.
The column names should match the below pattern:
"Test Case ID"
"Title"
"Objective"
"Pre-conditions": [
      ...
],
"Test Steps": [
    ...
],
"Expected Result"
"Priority"
"""

import pandas as pd
import orjson
import argparse
import logging
import sys
from pathlib import Path


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description="Convert UAT test cases JSON to Excel with exploded steps."
    )
    parser.add_argument(
        "--input",
        "-i",
        default="uat_test_cases.json",
        help="Input JSON file path (default: uat_test_cases.json)",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="uat_testcases.xlsx",
        help="Output Excel file path (default: uat_testcases_steps.xlsx)",
    )
    return parser.parse_args()


def main():
    setup_logging()
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        logging.error(f"Input file not found: {input_path}")
        sys.exit(1)

    try:
        with open(input_path, "rb") as f:
            data = orjson.loads(f.read())
    except Exception as e:
        logging.error(f"Failed to read or parse JSON: {e}")
        sys.exit(1)

    if not isinstance(data, list) or not data:
        logging.error("Input JSON must be a non-empty list of test cases.")
        sys.exit(1)

    df = pd.DataFrame(data)
    if "Test Steps" not in df.columns:
        logging.error("'Test Steps' column not found in input JSON.")
        sys.exit(1)

    # Explode steps
    df = df.explode("Pre-conditions").reset_index(drop=True)
    df = df.explode("Test Steps").reset_index(drop=True)

    # For each test case, keep other columns only for the first step, blank for the rest
    mask = df.duplicated(subset=["Pre-conditions" , "Test Case ID"])
    for col in df.columns:
        if col not in ["Test Steps"]:
            df.loc[mask, col] = ""

    try:
        df.to_excel(output_path, index=False)
        logging.info(f"Excel file written to: {output_path}")
    except Exception as e:
        logging.error(f"Failed to write Excel file: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
