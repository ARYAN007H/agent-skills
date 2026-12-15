# csvclean v1.0.0

Trim whitespace, drop blank rows, and validate consistent column counts in CSV files.

## Install & Usage
```bash
pip install -e .
csvclean input.csv -o clean.csv
# or without installing:
PYTHONPATH=src python3 -m csvclean.cli input.csv -o clean.csv
```

Reads stdin when `input.csv` is `-`, writes stdout when `-o` is omitted, and exits `2` on inconsistent column counts unless `--allow-ragged` is passed.
