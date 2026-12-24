from src.sample_data import build_sample_station, load_csv, load_json
from src.numpy_analysis import analyze_readings


def main() -> None:
    print("DATA MODEL & PYTHON FOUNDATIONS")
    print("Student: Saleh Mohamed Ali | Reg. No.: 2600520092")

    # CO1: model objects, type hints and mutability.
    station = build_sample_station()
    print("\n--- CO1: Python data model ---")
    print("Station:", station.station_id)
    print("Location:", station.location.name)
    print("Coordinates (tuple):", station.coordinates)
    print("Number of readings (list):", len(station.readings))
    print("Supported parameters (set):", station.supported_parameters)
    print("Latest values (dict):", station.latest_by_parameter)

    # Reading is mutable: update a measurement value.
    first_reading = station.readings[0]
    old_value = first_reading.value
    first_reading.value = old_value + 0.5
    print(f"Mutable reading value: {old_value} -> {first_reading.value}")

    # Location is frozen/immutable. Uncommenting the next line raises FrozenInstanceError:
    # station.location.name = "Changed name"

    # CO2: load typed record fields from both documented file formats.
    print("\n--- CO2: CSV and JSON records ---")
    csv_rows = load_csv()
    json_rows = load_json()
    print("CSV records loaded:", len(csv_rows))
    print("JSON records loaded:", len(json_rows))
    print("CSV field names:", list(csv_rows[0].keys()))
    print("First JSON record:", json_rows[0])

    # CO3: NumPy numeric analysis.
    analyze_readings(csv_rows)


if __name__ == "__main__":
    main()
