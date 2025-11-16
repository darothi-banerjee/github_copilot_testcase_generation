# Overview

This repository demonstrates a practical workflow for generating high-quality UAT test cases using **GitHub Copilot in Agent Mode**.
The pipeline begins with natural-language requirements, converts them into structured JSON test cases, and finally formats them into a readable Excel file using a Python script.

This project showcases how AI can augment QA workflows while preserving the structure and consistency needed for automation pipelines.

<video src="demo.MOV" controls width="800"></video>

---

# Repository Structure

```
.
├── parsing_to_excel.py         # Converts Copilot-generated JSON into a readable Excel file
├── prompt.txt                  # Prompt used in Copilot Agent Mode to generate test cases
├── requirements.txt            # Python dependencies
├── uat_requirement.txt         # Input requirement text for test case generation
├── uat_test_cases.json         # Sample AI-generated test cases (JSON)
└── uat_test_cases.xlsx         # Final Excel output produced by the script
```

---

# How It Works

## 1. Write or update your UAT requirement

Add or edit your requirement text in **`uat_requirement.txt`**.

## 2. Use GitHub Copilot Agent Mode

**Model:** GPT-4.1 (Copilot Agent Mode)

Provide Copilot with the contents of **`prompt.txt`**.
The prompt instructs Copilot to:

* Read `uat_requirement.txt`
* Generate structured UAT test cases
* Return them in **strict JSON format**
* Save them to `uat_test_cases.json`
* Use consistent field names compatible with the automation pipeline
* Output **Pre-conditions** and **Test Steps** as arrays

### Required JSON fields

* Test Case ID
* Title
* Objective
* Pre-conditions
* Test Steps
* Expected Result
* Priority

## 3. Convert JSON to Excel

```bash
parsing_to_excel.py
```

The script will:

* Read `uat_test_cases.json` using `orjson`
* Convert the data into a DataFrame
* Expand multi-step arrays into individual rows
* Apply readable formatting (metadata stays on the first step)
* Output the final Excel file as **`uat_test_cases.xlsx`**

The resulting Excel sheet is clean, clear, and ready for documentation or import into test management tools.

---

# Installation & Setup

## 1. Create a virtual environment

```bash
python -m venv .venv
```

## 2. Activate it

**macOS/Linux**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Run the parser

```bash
python parsing_to_excel.py
```

The formatted Excel file (`uat_test_cases.xlsx`) will appear in the repository root.

---

# Customization

You can generate new test cases by:

* Updating `uat_requirement.txt`
* Re-running the Copilot prompt
* Running `parsing_to_excel.py` again

You can also extend:

* JSON structure
* Additional metadata fields
* Excel formatting or rules

The script is designed to be simple and easy to modify.

---

# Purpose of This Project

This repository serves as a reusable pattern for:

* AI-assisted test case generation
* Producing structured JSON outputs for automation
* Reliable parsing and Excel formatting
* QA teams exploring Copilot Agent workflows
* Building internal tools for test documentation
