import requests
from openpyxl import Workbook

API_URL = "https://anapioficeandfire.com/api/characters"


def get_all_characters():
    """
    Fetch all characters from the API using pagination.
    """
    characters = []
    page = 1
    page_size = 50

    while True:
        try:
            response = requests.get(
                API_URL,
                params={
                    "page": page,
                    "pageSize": page_size
                },
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            # Stop when there are no more characters
            if not data:
                break

            characters.extend(data)

            print(f"Page {page} fetched: {len(data)} characters")

            page += 1

        except requests.exceptions.RequestException as e:
            print("Error while accessing API:", e)
            break

    return characters


def process_characters(characters):
    """
    Create character data with number of seasons.
    """

    character_data = []

    for character in characters:

        name = character.get("name")

        # Some characters may not have a name
        if not name:
            name = "Unknown"

        tv_series = character.get("tvSeries", [])

        # Number of seasons/series the character appeared in
        number_of_seasons = len(tv_series)

        character_data.append({
            "name": name,
            "number_of_seasons": number_of_seasons
        })

    return character_data


def sort_characters(character_data):
    """
    Sort characters according to number of appearances
    in descending order.
    """

    return sorted(
        character_data,
        key=lambda x: x["number_of_seasons"],
        reverse=True
    )


def create_excel(character_data):
    """
    Create Excel file containing sorted character data.
    """

    workbook = Workbook()
    worksheet = workbook.active

    worksheet.title = "Characters"

    # Header
    worksheet.append([
        "Character Name",
        "Number of Seasons"
    ])

    # Data
    for character in character_data:
        worksheet.append([
            character["name"],
            character["number_of_seasons"]
        ])

    # Adjust column widths
    worksheet.column_dimensions["A"].width = 35
    worksheet.column_dimensions["B"].width = 20

    # Save Excel file
    workbook.save("characters.xlsx")


def main():

    print("Fetching characters from API...\n")

    # Step 1: Get all characters
    characters = get_all_characters()

    print(f"\nTotal characters fetched: {len(characters)}")

    # Step 2: Find number of seasons
    character_data = process_characters(characters)

    # Step 3: Sort according to number of appearances
    sorted_characters = sort_characters(character_data)

    # Display sorted data
    print("\nCharacters sorted by number of seasons:\n")

    for character in sorted_characters:
        print(
            character["name"],
            "->",
            character["number_of_seasons"],
            "seasons"
        )

    # Step 4: Create Excel file
    create_excel(sorted_characters)

    print("\ncharacters.xlsx created successfully!")


if __name__ == "__main__":
    main()