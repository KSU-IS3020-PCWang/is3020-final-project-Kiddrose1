
# IS 3020 Final Project

## Student and Project Information

- Student name: Donald Idugboe
- GitHub username: Kiddrose1
- Project title: Personal Income and Expense Tracker
- Application purpose: Help users manage income, expenses, and remaining balances.

## How to Run the Application

1. Open the project in PyCharm.
2. Configure a Python 3 interpreter.
3. Open income_expense_tracker.py.
4. Click the green Run button.
5. Select an option from the console menu.

No external Python packages are required.

## Major Features

- Add income and expense transactions.
- View transaction history.
- Calculate total income and expenses.
- Display remaining balance.
- Delete transactions with confirmation.
- Automatically save and load transactions.
- Validate user input.

## Python Concepts Used

- Functions organize application features.
- Lists and dictionaries store transaction information.
- Loops repeat the menu and validate inputs.
- Conditional statements process menu selections.
- CSV file handling provides persistent storage.
- Exception handling manages invalid inputs and file errors.

## Data Files

The data/transactions.csv file stores transaction records.

Fields:
- date: Transaction date
- type: Income or expense
- category: Transaction category
- description: Transaction details
- amount: Transaction amount

## Testing Summary

The application was tested in PyCharm for:
- Adding income and expenses.
- Viewing transaction history.
- Calculating financial balances.
- Deleting transactions.
- Cancelling transaction deletion.
- Saving and loading transactions.
- Rejecting invalid dates.
- Rejecting non-finite amounts.
- Rejecting empty categories and descriptions.
- Handling invalid menu selections.

File-related error handling is included in the code.

## AI Use

ChatGPT assisted with project development, input validation,
deletion confirmation, file handling, and documentation.
Additional details are provided in AI_USAGE.md.
