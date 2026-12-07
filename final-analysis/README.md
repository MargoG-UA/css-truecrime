# HW4
This repository contains a pipeline for the prepocessing, cleaning, and merging of Reddit comments from 10-2025 to 05-2026.
THe main goal of the processig is to remove non-informative and technical fields, filter out the content, convert timestamps into other format and optimize file format and storage using the parquet format.

## Project Structure and process:
### 1) submissions.ipynb:
- Extracted 3 rows for each month.
- Checked for columns present in some months but missing in others.
- Кemoved columns not present in all months.
- Merged all data into Parquet format.
- Removed columns with ≥90% missing values ​​or where ≥99% of values ​​were identical.
- Checked for and removed duplicates (none were found).
- Removed unnecessary columns.
### 2) comments.ipynb:
- Extracted 3 rows for each month.
- Observed that the number of columns varied.
- Removed columns that were not present in all datasets.
- Merged all data into Parquet format.
- Dropped columns with ≥90% missing values ​​or ≥99% of a single value.
- Checked for and removed duplicates (none were found).
- Removed columns deemed unnecessary.
### 3) finalmerge.ipynb:
- Merging the two existing Parquet datasets (comments and posts).
- Splitting the merged dataset into 4 parts based on the hash of the ID to ensure it fits into RAM.
- Retaining only the necessary rows; removing the rest.
- Filtering out and removing rows containing empty values, `null`, `deleted`, or `removed` entries.
- Removing other unnecessary columns.
- Converting time values ​​from raw numbers into a date-time format.

## Result of work
### The output is a cleaned, deduplicated, and structured dataset in .parquet format, ready for analytics and visualization:
- A consistent column schema, with sparse fields (>90% missing values) and non-informative fields (>99% identical values) removed.
- No empty, `null`, `deleted`, or `removed` records.
- Timestamps are stored in a user-friendly date-time format, not as a raw numeric UTC/Unix timestamp values.
