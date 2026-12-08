
# AI Improvement Record

## Original Development

The original application was developed in PyCharm as a
menu-driven personal income and expense tracker with
transaction management, financial summaries, and CSV
file storage. The working version was tested and
pushed to GitHub.

## AI Tools Used

- OpenAI ChatGPT

## Improvements Requested

- Improve transaction date validation.
- Prevent invalid transaction amounts.
- Add confirmation before deleting transactions.
- Prevent empty categories and descriptions.
- Improve CSV file handling and documentation.

## Changes Accepted

- Date validation: Used datetime to reject invalid dates.
  I tested this by entering an incorrect date.

- Amount validation: Used math.isfinite() to prevent
  invalid numerical values. I tested this using nan.

- Deletion confirmation: Added a confirmation prompt to
  prevent accidental deletion. I cancelled a deletion
  and verified that the transaction remained.

- Empty input validation: Added loops to require categories
  and descriptions. I tested both by leaving them blank.

- File handling: Improved the CSV file path and error
  handling to make transaction storage more reliable.

## Changes Rejected or Revised

The existing five-option menu was retained while improvements
were made to the individual functions.

## What I Learned

This project helped me understand how functions, loops,
conditional statements, lists, dictionaries, exception
handling, and CSV files work together in a Python application.
I also learned how input validation prevents incorrect data
and how GitHub tracks changes through commits.
