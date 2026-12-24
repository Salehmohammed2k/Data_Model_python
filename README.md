# Data Model & Python Foundations

**Student:** Saleh Mohamed Ali  
**Registration number:** 2600520092

This project implements the three outcomes shown in the project sheet:

- **CO1:** Refactor a Java-style record into Python models for locations, dates, environmental readings, pollutant/parameter names and units. Use a clear project structure, type hints and sample objects. Demonstrate mutable and immutable objects.
- **CO2:** Design typed records with `dataclasses`; choose suitable `list`, `dict`, `set` and `tuple` fields; create sample records; document JSON/CSV field names.
- **CO3:** Load numeric fields into NumPy arrays; demonstrate array shape and dtype, basic statistics, broadcasting and vectorized calculations; compare vectorization with Python loops.

## Requirements

- Python 3.10+
- NumPy

## Run in PyCharm

1. Extract the ZIP file.
2. Open the extracted `2600520092_Data_Model_Python_Foundations` folder in PyCharm.
3. Open the PyCharm terminal and run:

   ```bash
   pip install -r requirements.txt
   ```

4. Run `main.py`.

## Project structure

```text
2600520092_Data_Model_Python_Foundations/
├── data/
│   ├── readings.csv
│   └── readings.json
├── src/
│   ├── __init__.py
│   ├── models.py
│   ├── sample_data.py
│   └── numpy_analysis.py
├── tests/
│   └── test_models.py
├── main.py
├── requirements.txt
└── README.md
```

## Data field documentation

| Field | Type | Meaning |
|---|---|---|
| location_id | string | Unique location code |
| location_name | string | Name of monitoring location |
| latitude | float | Latitude coordinate |
| longitude | float | Longitude coordinate |
| recorded_at | ISO 8601 string | Date and time of reading |
| parameter | string | Pollutant/measurement name |
| value | float | Numeric reading |
| unit | string | Measurement unit |

The CSV uses a header row with these exact field names. The JSON file stores a list of reading objects with the same field names.

## Concepts demonstrated

- `dataclass` and type annotations
- Frozen dataclasses for immutable location metadata
- Mutable reading objects
- `list`, `dict`, `set` and `tuple`
- JSON and CSV input
- NumPy array shape, dtype, mean, minimum, maximum and standard deviation
- Broadcasting and vectorized conversion
- A small loop-versus-vectorization timing demonstration

## Run tests

```bash
python -m unittest discover -s tests -v
```
