
import os

# ============================================================
# DATASET GENERATOR
# Location: C:\Users\brian\Downloads\data
# ============================================================

BASE_DIR = os.path.join(
    os.path.expanduser("~"),
    "Downloads",
    "data"
)

os.makedirs(BASE_DIR, exist_ok=True)


def write_file(filename, content):
    path = os.path.join(BASE_DIR, filename)

    with open(path, "w", encoding="utf-8") as file:
        file.write(content.strip() + "\n")

    print(f"[CREATED] {filename}")


# ============================================================
# 1. REQUIREMENTS
# ============================================================

requirements = """
R1 The battery-life figure is a guarantee: it must hold with every
   current at its datasheet maximum, not typical.

R2 Deployment temperature is -10 C. Use the cell capacity at that
   temperature rather than the nominal capacity at 25 C.

R3 Assume the radio uses the configured maximum number of retries
   on every report.

R4 Treat battery self-discharge as a constant drain over the
   entire operating life.

R5 Battery life ends when the usable capacity is completely exhausted.

R6 Supply voltage is assumed to remain at the specified operating
   voltage throughout the calculation.

R7 All current values must be converted into consistent units
   before calculating average current consumption.

R8 The microcontroller operating states are mutually exclusive.
   No two operating states consume current simultaneously.

R9 Sleep current applies during every period not occupied by
   CPU, radio transmission, radio reception or sensor operation.

R10 Each reporting cycle consists of CPU processing, radio
    transmission, radio reception and sensor acquisition.

R11 Transmission duration is specified per attempt. Every retry
    repeats the complete transmission window.

R12 Radio reception occurs once per reporting cycle, irrespective
    of the number of transmission attempts.

R13 Sensor acquisition occurs once per reporting cycle and is
    not repeated during radio retries.

R14 CPU processing occurs once per reporting cycle.

R15 The reporting interval is measured from the beginning of one
    reporting cycle to the beginning of the next cycle.

R16 The sum of active operating-state durations must not exceed
    the reporting interval.

R17 Firmware configuration changes must be considered when
    determining the reporting interval and retry count.

R18 Self-discharge is calculated from nominal cell capacity,
    not temperature-adjusted usable capacity.

R19 The self-discharge percentage is an annual rate and must be
    converted into an equivalent hourly or second-based drain.

R20 The final battery-life estimate must account for both
    electronic consumption and cell self-discharge.

R21 No additional current-consuming states should be assumed
    unless explicitly documented in the MCU datasheet.

R22 Maximum datasheet currents must be used for every operating
    state in the guaranteed worst-case calculation.

R23 The temperature-adjusted usable capacity must be applied
    before calculating the final operating lifetime.

R24 Each firmware configuration is valid from its corresponding
    boot event until another configuration is introduced.

R25 Missing or incomplete cycle records must not be interpreted
    as proof of zero current consumption.
"""

write_file("requirements.txt", requirements)


# ============================================================
# 2. MCU DATASHEET
# ============================================================

mcu_datasheet = """
MICROCONTROLLER AND RADIO MODULE DATASHEET
==========================================

Document ID: MCU-RADIO-100
Revision: 2.4
Supply voltage: 3.0 V
Operating temperature: -20 C to 60 C
Nominal clock frequency: 32 MHz

1. SUPPLY CURRENT BY OPERATING STATE
------------------------------------

State             Typical       Maximum
Sleep             1.5 uA        6 uA
CPU active        3.2 mA        4.0 mA
Radio TX          18 mA         22 mA
Radio RX          9 mA          11 mA
Sensor            1.2 mA        1.5 mA

All current measurements are taken at 3.0 V.

Maximum values are guaranteed upper limits under the
specified datasheet operating conditions.

2. OPERATING STATE DEFINITIONS
------------------------------

SLEEP:
The microcontroller remains in its low-power sleep state.
Sleep current applies whenever no other operating state
is active.

CPU ACTIVE:
The processor executes application instructions, prepares
sensor measurements and constructs radio packets.

RADIO TX:
The radio transmits a complete packet to the receiving
gateway. Transmission current applies throughout the
configured transmission window.

RADIO RX:
The receiver listens for acknowledgements and incoming
communication. Reception occurs once per reporting cycle.

SENSOR:
The sensor acquisition subsystem performs a measurement.
Sensor current applies throughout the acquisition window.

3. STATE EXCLUSIVITY
--------------------

The operating states run one after another.

They never operate in parallel.

When the device is transmitting, CPU active current is
not added to radio transmission current.

When the sensor is acquiring data, radio and CPU currents
are not simultaneously added.

Sleep current applies during all remaining time.

4. RADIO SPECIFICATIONS
-----------------------

Radio transmission current, maximum: 22 mA
Radio reception current, maximum: 11 mA

Transmission time is specified per attempt.

A retry repeats the complete transmission window.

Radio reception occurs once per reporting cycle.

The maximum number of retries is defined by firmware.

5. PROCESSING SPECIFICATIONS
----------------------------

CPU active duration: Defined by firmware cycle records.
CPU active maximum current: 4.0 mA.

CPU processing occurs once per reporting cycle.

6. SENSOR SPECIFICATIONS
------------------------

Sensor acquisition maximum current: 1.5 mA.

Sensor acquisition duration is defined by firmware.

Sensor acquisition occurs once per reporting cycle.

7. POWER MANAGEMENT
-------------------

The system uses a mutually exclusive state scheduler.

No additional parallel processing or radio consumption
should be assumed in the basic power model.

The device enters sleep whenever all scheduled activities
have completed.

8. MEASUREMENT NOTES
--------------------

Typical values describe representative operating conditions.

Maximum values are the appropriate values for guaranteed
worst-case energy calculations.

All current values refer to the 3.0 V supply rail.

The device is designed for periodic low-power reporting.

9. DATASHEET LIMITATIONS
------------------------

The datasheet does not provide a separate current figure
for firmware initialization.

The datasheet does not provide an additional current figure
for packet preparation outside CPU active operation.

No additional operating states should be invented.
"""

write_file("mcu_datasheet.txt", mcu_datasheet)


# ============================================================
# 3. BATTERY CELL DATASHEET
# ============================================================

cell_datasheet = """
PRIMARY LITHIUM CELL DATASHEET
==============================

Document ID: CELL-LI-1000
Revision: 1.7

1. GENERAL SPECIFICATIONS
-------------------------

Cell chemistry: Primary lithium
Nominal capacity: 1000 mAh
Reference temperature: 25 C
Reference discharge load: 2 mA
Nominal operating voltage: 3.0 V

2. TEMPERATURE CHARACTERISTICS
-------------------------------

Reference temperature: 25 C
Deployment temperature: -10 C

Usable capacity at 25 C: 100 % of nominal capacity
Usable capacity at -10 C: 80 % of nominal capacity

Temperature derating must be applied to nominal capacity
before calculating the battery operating lifetime.

3. SELF-DISCHARGE
-----------------

Annual self-discharge rate: 2 %
Reference temperature: 25 C

Self-discharge is specified as a percentage of nominal
capacity per year.

For this engineering model, self-discharge is treated
as a constant drain throughout the battery lifetime.

The self-discharge drain must be included alongside
the electronic load.

4. CAPACITY CHARACTERISTICS
---------------------------

Nominal capacity: 1000 mAh
Temperature-adjusted capacity at -10 C: 800 mAh

The nominal capacity is a reference value measured under
the specified reference conditions.

The usable capacity depends on deployment temperature.

5. DISCHARGE CONDITIONS
----------------------

Reference discharge current: 2 mA
Reference temperature: 25 C

Actual device consumption depends on its reporting
interval, active-state durations and operating currents.

6. BATTERY LIFE CALCULATION NOTES
---------------------------------

The usable capacity at deployment temperature must be
used as the available capacity.

Self-discharge is based on nominal capacity.

Electronic current consumption and self-discharge
must both be included.

The operating lifetime ends when usable capacity
has been exhausted.

7. LIMITATIONS
--------------

The datasheet does not specify a separate capacity
derating factor for individual MCU operating states.

No additional capacity correction should be assumed.

The specified temperature adjustment applies to the
overall usable cell capacity.

The annual self-discharge rate is treated as constant
for the purposes of the engineering model.
"""

write_file("cell_datasheet.txt", cell_datasheet)


# ============================================================
# 4. FIRMWARE LOG
# ============================================================

fw_log = []

fw_log.extend([
    "[boot 0412] fw=1.8.2 report_interval_s=60 max_tx_retries=3",
    "[boot 0413] fw=1.8.3 report_interval_s=60 max_tx_retries=3",
    "[cycle] cpu_ms=12 tx_ms=6 rx_ms=40 sensor_ms=200",
    "[boot 0507] fw=2.0.0 report_interval_s=30 max_tx_retries=2",

    "[info] tx_ms is per attempt; a retry repeats the TX window only",
    "[info] rx_ms and sensor_ms occur once per cycle",
    "[info] cpu_ms occurs once per cycle",
    "[info] states execute sequentially",
    "[info] sleep fills the remaining reporting interval",

    "[config] supply_voltage_v=3.0",
    "[config] deployment_temperature_c=-10",
    "[config] cell_nominal_capacity_mah=1000",
    "[config] cell_usable_capacity_percent=80",
    "[config] cell_self_discharge_percent_year=2",

    "[diagnostic] state_scheduler=sequential",
    "[diagnostic] concurrent_states=disabled",
    "[diagnostic] radio_acknowledgement=enabled",
    "[diagnostic] sensor_sampling=enabled"
])


# Initial firmware boots
for day in range(610, 615):
    fw_log.append(
        f"[boot {day}] fw=2.0.1 "
        "report_interval_s=30 max_tx_retries=2"
    )


# Initial reporting cycles
for i in range(1, 11):
    fw_log.append(
        f"[cycle {i:04d}] "
        "cpu_ms=12 tx_ms=6 rx_ms=40 sensor_ms=200"
    )


# Diagnostic events
fw_log.extend([
    "[diagnostic] firmware_initialization=complete",
    "[diagnostic] reporting_scheduler=active",
    "[diagnostic] battery_monitor=enabled",
    "[diagnostic] watchdog=enabled",
    "[diagnostic] operating_mode=periodic_reporting"
])


# Generate 250 additional cycles
for i in range(1, 251):
    fw_log.append(
        f"[cycle {i:04d}] "
        "cpu_ms=12 tx_ms=6 rx_ms=40 sensor_ms=200"
    )


# Firmware records
fw_log.extend([
    "[firmware] version=1.8.2 status=archived",
    "[firmware] version=1.8.3 status=archived",
    "[firmware] version=2.0.0 status=previous",
    "[firmware] version=2.0.1 status=current",

    "[configuration] parameter=report_interval_s value=30",
    "[configuration] parameter=max_tx_retries value=2",
    "[configuration] parameter=supply_voltage_v value=3.0",

    "[configuration] parameter=cpu_duration_ms value=12",
    "[configuration] parameter=tx_duration_ms value=6",
    "[configuration] parameter=rx_duration_ms value=40",
    "[configuration] parameter=sensor_duration_ms value=200",

    "[power] sleep_current_max_ua=6",
    "[power] cpu_current_max_ma=4.0",
    "[power] tx_current_max_ma=22",
    "[power] rx_current_max_ma=11",
    "[power] sensor_current_max_ma=1.5",

    "[battery] nominal_capacity_mah=1000",
    "[battery] temperature_c=-10",
    "[battery] usable_capacity_percent=80",
    "[battery] self_discharge_percent_year=2",

    "[status] firmware_integrity=passed",
    "[status] configuration_validation=passed",
    "[status] operating_state_validation=passed",
    "[status] sensor_initialization=passed",
    "[status] radio_initialization=passed",
    "[status] battery_monitor_initialization=passed"
])


# Generate another 250 reporting cycles
for i in range(251, 501):

    fw_log.append(
        f"[cycle {i:04d}] "
        "cpu_ms=12 tx_ms=6 rx_ms=40 sensor_ms=200"
    )

    if i % 25 == 0:
        fw_log.append(
            f"[report] cycle={i:04d} "
            "transmission=completed retries=2"
        )

    if i % 50 == 0:
        fw_log.append(
            f"[diagnostic] cycle={i:04d} "
            "scheduler=normal battery_monitor=active"
        )


write_file("fw.log", "\n".join(fw_log))


# ============================================================
# 5. DATASET METADATA
# ============================================================

metadata = """
ENGINEERING BATTERY-LIFE DATASET
================================

Dataset version: 2.0
Dataset type: Embedded system battery-life analysis
System category: Wireless sensor device

FILES
-----

1. requirements.txt
2. mcu_datasheet.txt
3. cell_datasheet.txt
4. fw.log
5. dataset_metadata.txt

CORE ENGINEERING PARAMETERS
----------------------------

Supply voltage: 3.0 V
Deployment temperature: -10 C
Nominal battery capacity: 1000 mAh
Usable battery capacity: 800 mAh
Annual self-discharge: 2 %

MCU MAXIMUM CURRENTS
--------------------

Sleep: 6 uA
CPU active: 4.0 mA
Radio TX: 22 mA
Radio RX: 11 mA
Sensor: 1.5 mA

FIRMWARE CONFIGURATIONS
-----------------------

Firmware 1.8.2:
Reporting interval: 60 seconds
Maximum retries: 3

Firmware 1.8.3:
Reporting interval: 60 seconds
Maximum retries: 3

Firmware 2.0.0:
Reporting interval: 30 seconds
Maximum retries: 2

Firmware 2.0.1:
Reporting interval: 30 seconds
Maximum retries: 2

LATEST OPERATIONAL CYCLE
------------------------

CPU duration: 12 ms
TX duration: 6 ms per attempt
RX duration: 40 ms
Sensor duration: 200 ms

Transmission retries repeat TX only.

RX, CPU and sensor operations occur once per cycle.

Operating states are mutually exclusive.

Sleep occupies the remaining reporting interval.

DATASET APPLICATIONS
--------------------

Battery-life estimation
Engineering requirement verification
Datasheet information extraction
Firmware configuration analysis
Worst-case power consumption analysis
Unit conversion and dimensional analysis
Self-discharge modelling
Technical reasoning and evidence-based calculations
"""

write_file("dataset_metadata.txt", metadata)


# ============================================================
# 6. GENERATE DATASET SUMMARY
# ============================================================

print("\n" + "=" * 55)
print("DATASET GENERATION COMPLETE")
print("=" * 55)

total_bytes = 0
total_lines = 0

for filename in sorted(os.listdir(BASE_DIR)):

    path = os.path.join(BASE_DIR, filename)

    if os.path.isfile(path):

        size = os.path.getsize(path)

        with open(path, "r", encoding="utf-8") as file:
            lines = sum(1 for _ in file)

        total_bytes += size
        total_lines += lines

        print(
            f"{filename:<25} "
            f"{lines:>6} lines "
            f"{size:>10,} bytes"
        )


print("-" * 55)
print(f"Total files: {len(os.listdir(BASE_DIR))}")
print(f"Total lines: {total_lines:,}")
print(f"Total size: {total_bytes:,} bytes")
print(f"\nDataset location:\n{BASE_DIR}")
print("=" * 55)
