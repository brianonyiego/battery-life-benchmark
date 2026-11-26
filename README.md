# Battery-Life Benchmark

A generator for a worst-case battery-life reasoning dataset. It produces MCU and cell datasheets, a list of engineering requirements, and a noisy firmware log, so you can test whether a person or a model can extract the right evidence and calculate a guaranteed battery life for a wireless sensor.

## Overview

The task is to estimate the guaranteed battery life of a periodic-reporting wireless sensor device. The answer depends on combining facts from several documents, applying the stated requirements, and avoiding a number of deliberate traps. The script is pure Python and has no third-party dependencies.

## Generated Files

Running the script creates five files:

- `requirements.txt`: 25 numbered requirements (R1 to R25) that define the calculation rules.
- `mcu_datasheet.txt`: supply current by operating state (typical and maximum), state definitions and radio specifications.
- `cell_datasheet.txt`: nominal capacity, temperature derating and self-discharge rate for the primary lithium cell.
- `fw.log`: a firmware log with boot events, configuration changes and roughly 500 repetitive cycle records.
- `dataset_metadata.txt`: a summary of the core parameters and firmware configurations.

## Usage

Requires Python 3.8 or newer.

```bash
python generate_dataset.py
```

By default the files are written to a `data` folder inside your Downloads directory (`~/Downloads/data`). To change the location, edit the `BASE_DIR` variable at the top of the script.

At the end of the run the script prints a summary of the files created, with line counts and sizes.

## What the Dataset Tests

The dataset is designed to check evidence-based engineering reasoning, including:

- Picking the current firmware configuration instead of stale or archived ones.
- Using maximum datasheet currents rather than typical values for a guaranteed worst case.
- Using the temperature-derated capacity for lifetime, and the nominal capacity for self-discharge.
- Counting transmission attempts correctly when retries repeat only the TX window.
- Converting an annual self-discharge percentage into an equivalent current.
- Treating operating states as mutually exclusive and filling the remainder of each interval with sleep.
- Finding the few relevant lines inside a large amount of repetitive log noise.

## Known Limitations

- The script does not include an answer key or solver yet.
- Cycle numbers in `fw.log` repeat in the early part of the log, and some `[cycle]` lines are not tied to a specific boot event.
- The number of hours per year (8760 or 8766) is not pinned in the requirements, which changes the result slightly.
- The summary at the end counts every item in the output folder, not just the generated files.

## Contributing

Issues and pull requests are welcome. Good contributions include a reference solver, additional traps, cleaner log numbering, and variants with different cells or operating conditions.

## License

Choose a license for the repository (for example MIT) and add a `LICENSE` file.
