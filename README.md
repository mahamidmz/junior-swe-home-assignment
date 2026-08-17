# Junior Software Engineer Home Assignment

## Overview

This project is a solution for the Junior Software Engineer home assignment.

The goal is to process raw invoice records extracted using OCR and convert the messy input into clean and validated data.

The program processes each invoice and produces two outputs:

- A list of clean, valid records.
- A list of flagged records, including a reason explaining why each record was flagged.

---

## How to Run

### Requirements

- Python 3.9 or newer
- No external Python packages are required

### Run the program

From the project directory, run:

```bash
python main.py
```

The program will process the provided sample invoice records and print:

```text
--- Clean Records ---
```

and

```text
--- Flagged Records ---
```

Each flagged record contains a `reason` field describing the problem that was detected.

---

## Solution Approach

The solution is divided into three main parts:

1. Amount normalization
2. Date normalization
3. Record validation and duplicate handling

The main function is:

```python
process_records(raw_records)
```

It returns:

```python
(clean_records, flagged_records)
```

---

## Amount Normalization

Invoice amounts may contain formatting characters or OCR mistakes.

The program:

- Removes leading and trailing whitespace.
- Removes `$` currency symbols.
- Removes commas.
- Converts the cleaned value to a floating-point number.
- Detects missing or invalid amounts.

The solution also handles several common OCR character mistakes.

For example:

```text
95O.5
```

contains the capital letter `O` instead of the number `0`.

The program corrects it to:

```text
950.5
```

The following OCR substitutions are supported:

```text
O / o -> 0
I / l / i -> 1
Z / z -> 2
S / s -> 5
B -> 8
```

If an amount cannot be converted to a valid number, the record is flagged.

Negative amounts are also considered invalid and are flagged.

---

## Date Normalization

The input records contain dates in several different formats.

The program supports:

```text
YYYY-MM-DD
YYYY/MM/DD
MM/DD/YYYY
Jan 8, 2024
January 8, 2024
```

All successfully parsed dates are converted to the standard format:

```text
YYYY-MM-DD
```

For example:

```text
01/06/2024
```

becomes:

```text
2024-01-06
```

and:

```text
Jan 8, 2024
```

becomes:

```text
2024-01-08
```

Dates that cannot be parsed are flagged as invalid.

---

## Validation Rules and Assumptions

I used the following assumptions while validating the records.

### Invalid Amounts

A record is flagged when:

- The amount is missing.
- The amount is `N/A`.
- The amount cannot be converted to a number.
- The amount is negative.

### Invalid Dates

A record is flagged when the date cannot be parsed using one of the supported date formats.

For example:

```text
2024-13-40
```

is considered invalid because month `13` and day `40` are not valid.

### Suspicious Old Dates

For this assignment, I decided to treat invoice dates before the year 2023 as suspicious.

This does not necessarily mean that the invoice is incorrect, but it is old enough that I would prefer to flag it for manual review.

For example:

```text
2019-01-10
```

is flagged as a suspiciously old date.

### Missing Vendor

A vendor name is expected for every invoice.

If the vendor field is empty, the record is flagged.

### Duplicate Records

The program keeps track of invoice IDs from records that have already been successfully processed as clean records.

If another record later contains the same invoice ID, it is flagged as a duplicate of an already processed clean record.

---

## Edge Cases

The provided dataset contained several useful edge cases.

### OCR Character Error

```text
95O.5
```

The letter `O` appears where a zero should appear.

The program corrects this before converting the amount to a number.

### Missing Amount

```text
N/A
```

and an empty amount value are considered invalid and are flagged.

### Different Date Formats

The dataset contains several valid date representations, including:

```text
2024-01-05
01/06/2024
Jan 8, 2024
2024/01/09
```

The program normalizes them into one consistent format.

### Invalid Date

```text
2024-13-40
```

cannot represent a valid calendar date and is therefore flagged.

### Negative Amount

```text
-450.00
```

is considered invalid according to the validation rules used for this assignment.

### Missing Vendor

A record with an empty vendor field is flagged.

### Duplicate Invoice

The sample data contains `INV-1001` twice.

The later occurrence is detected and flagged as a duplicate of the previously processed clean invoice.

### Old Invoice

The invoice dated:

```text
2019-01-10
```

is valid as a date, but it is flagged because the validation rule considers dates before 2023 suspicious.

---

## Testing and Validation

I tested the solution using the exact sample records provided in the assignment.

I reviewed the output to make sure that the different cases were handled as expected.

In particular, I checked that:

- `$1,200.00` is converted to `1200.0`.
- `95O.5` is corrected and converted to `950.5`.
- Different date formats are normalized.
- `N/A` amounts are flagged.
- Empty amounts are flagged.
- Negative amounts are flagged.
- Invalid dates are flagged.
- Missing vendors are flagged.
- Duplicate invoice IDs are detected.
- Old dates are flagged as suspicious.
- Every flagged record includes a reason explaining why it was flagged.

---

## AI Usage

I used Google Gemini as an AI assistant while working on this assignment.

I used it to help analyze the requirements, think through the data-cleaning logic, and develop an initial implementation for handling OCR-generated invoice records.

After getting an initial solution, I did not rely only on the generated code. I reviewed the implementation and ran it against the complete sample dataset provided in the assignment.

I checked the output record by record, especially the cases involving:

- OCR character mistakes.
- Multiple date formats.
- Invalid dates.
- Missing values.
- Negative amounts.
- Missing vendors.
- Duplicate records.
- Suspicious old dates.

This validation helped me confirm that the solution behaved as expected on all of the supplied sample records.

---

## AI Conversation

The Google Gemini conversation used during this assignment can be found here:

https://share.gemini.google/vA5f3VSde0BR

## Project Structure

```text
junior-swe-home-assignment/
│
├── main.py
├── README.md
└── .gitignore
```

### `main.py`

Contains:

- Amount normalization logic.
- Date normalization logic.
- Validation rules.
- Duplicate detection.
- The `process_records()` function.
- The sample dataset.
- Test execution and output.

### `README.md`

Contains:

- Solution explanation.
- Assumptions.
- Validation rules.
- Edge cases.
- Testing approach.
- AI usage explanation.
- AI conversation link.

---

## Author

**Mohammad Mahamid**
