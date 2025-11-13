def load_demo_data(filepath):
    """
    Load a small CSV file with simple Python (no pandas).
    Returns a list of dictionaries, one per country.
    """
    countries = []

    try:
        with open(filepath, "r") as file:
            lines = file.readlines()

            # remove the header (first line)
            header = lines[0].strip().split(",")

            # process each of the remaining lines
            for line in lines[1:]:
                values = line.strip().split(",")
                country_dict = {
                    header[i]: values[i] for i in range(len(header))
                }
                countries.append(country_dict)

    except FileNotFoundError:
        print("Error: CSV file not found!")

    return countries


def main():
    print("Welcome to 'The Wealth of Nations' project!")
    print("Loading demo data...")

    filepath = "data/demo_countries.csv"
    data = load_demo_data(filepath)

    print("Data loaded:")
    print(data)


if __name__ == "__main__":
    main()
