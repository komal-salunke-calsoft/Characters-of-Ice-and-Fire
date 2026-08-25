# Characters of Ice and Fire

A Python program that retrieves character data from the **An API of Ice and Fire**, calculates the number of seasons each character appeared in, sorts the characters, and stores the result in an Excel file.

## API Used

`https://anapioficeandfire.com/api/characters`

## Tasks

* Get all characters from the API.
* Find the number of seasons each character was part of.
* Sort characters by the number of seasons in descending order.
* Store the sorted data in an Excel file.

## Requirements

* Python 3.x
* `requests`
* `openpyxl`

## Installation

Install the required libraries:

```bash
pip install requests openpyxl
```

## Run the Project

```bash
python characters_api.py
```

## Output

The program creates:

```text
characters.xlsx
```

The Excel file contains:

| Character Name | Number of Seasons |
| -------------- | ----------------: |
| Character 1    |                 7 |
| Character 2    |                 6 |
| Character 3    |                 5 |

The data is sorted from the highest number of seasons to the lowest.

## Project Structure

```text
characters-of-ice-and-fire/
│
├── characters_api.py
├── characters.xlsx
├── README.md
└── .gitignore
```

## Working

```text
API
 ↓
Fetch all characters
 ↓
Count tvSeries
 ↓
Sort by number of seasons
 ↓
Create Excel file
```
