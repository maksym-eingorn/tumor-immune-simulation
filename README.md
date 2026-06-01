# Tumor–Immune Cell Interaction Simulation

A Python-based stochastic simulation of tumor growth, immune attack, cellular adaptation, and clonal reinforcement on a two-dimensional grid.

## Overview

This project models the interaction between tumor cells and immune cells on a 2D lattice. The current simulation includes:

- tumor proliferation
- spontaneous tumor cell death
- immune cell movement
- immune attack on neighboring tumor cells
- immune learning and clonal expansion after successful attacks
- reduced immune effectiveness after failed attacks
- tumor adaptation after surviving immune pressure
- scheduled cytotoxic treatment pulses

The model is intentionally simplified but biologically inspired. Its main purpose is to capture adaptive dynamics, local stochastic interactions, and selective pressure in a clear and modular Python codebase.

## Biological Motivation

The project explores a simplified computational analogue of several important biological ideas:

- tumor evolution under immune pressure
- reinforcement of effective immune cell behavior after cytotoxic events
- clonal expansion of successful immune cells
- tumor adaptation toward greater proliferation and survival

It is broadly inspired by concepts from:

- cancer evolutionary dynamics
- immune surveillance
- selective pressure and resistant clone emergence
- agent-based and spatial computational biology

The goal is not clinical realism. Instead, the aim is to provide a readable, extensible, biologically motivated simulation that demonstrates scientific programming and modular software design in Python.

## Project Structure

`main.py` — program entry point\
`simulation.py` — simulation control loop\
`treatment.py` — treatment protocol logic\
`stats.py` — simulation statistics, summary reporting, and CSV export\
`grid.py` — spatial grid logic, timestep updates, and cell interactions\
`cell.py` — `TumorCell` and `ImmuneCell` classes\
`constants.py` — tunable biological and simulation parameters\
`utils.py` — text-based grid printing helper\
`visualization.py` — colored grid visualization and animation helpers\
`validation.py` — validation of biological and simulation parameters\
`requirements.txt` — Python dependencies for visualization and animation

## How It Works

The simulation proceeds in discrete timesteps. During each timestep:

- tumor cells may die or divide
- scheduled cytotoxic treatment pulses increase tumor cell death probability when treatment is active
- immune cells inspect neighboring positions
- if adjacent to a tumor cell, an immune cell attempts a single attack
- successful attacks increase immune learning
- failed attacks increase tumor adaptation
- immune cells may clone after cytotoxic events
- if no attack occurs, immune cells may move to an empty neighboring position
- simulation statistics are recorded for cell counts, adaptive traits, treatment activity, and event totals
- the simulation stops early if the tumor is eradicated or reaches the grid boundary

The update scheme uses a randomized sequential order together with start-of-step snapshot protection. This reduces deterministic positional bias and prevents the same cell from being processed more than once within a timestep, while still allowing live-grid interactions during the update.

## How to Run

Install dependencies from the project directory with:

`pip install -r requirements.txt`

Run the simulation with:

`python main.py`

The program prints the grid every `PRINT_INTERVAL` timesteps and may terminate early if one of the stopping conditions is met. At the end of each run, the program prints a simulation summary with the stop reason, final cell counts, adaptive trait averages, and cumulative event counts.

Legend:

`T` = tumor cell\
`I` = immune cell\
`.` = empty space

If `ENABLE_VISUALIZATION` is `True`, the simulation displays a colored final grid. If `SAVE_ANIMATION` is `True`, it saves an animated GIF using `ANIMATION_FILENAME` as the output filename.

Visualization colors:

- red = tumor cell
- darker red = stronger tumor adaptation
- green = immune cell
- darker green = higher immune learning
- white = empty space

If `SAVE_CSV` is `True`, the program saves timestep-by-timestep statistics and the final summary using `TIME_SERIES_CSV_FILENAME` and `SUMMARY_CSV_FILENAME`.

If `TREATMENT_ENABLED` is `True`, treatment pulses are applied according to `TREATMENT_START_STEP`, `TREATMENT_INTERVAL`, and `TREATMENT_DURATION`.

## Key Modeling Features

### Tumor adaptation

Tumor cells track two adaptive traits:

- division boost
- death resistance

These traits increase after failed immune attacks, representing selective pressure toward more aggressive and more persistent tumor behavior.

### Treatment protocol

The project includes scheduled cytotoxic treatment pulses that increase tumor cell death probability during active treatment windows.

Tumor death resistance reduces both baseline and treatment-induced death probability.

### Simulation statistics

The project tracks cell counts, mean tumor adaptation, mean immune learning, treatment activity, and cumulative event counts over time. At the end of each run, it prints a compact summary of the final simulation state and event totals. The project can also export both time-series and summary statistics as CSV files.

### Immune learning

Immune cells track the learning level.

Successful attacks increase learning, which improves future cytotoxic event probability. Failed attacks reduce learning modestly.

### Randomized sequential update

Cells are processed in shuffled order each timestep. This helps reduce fixed geometric bias that would arise from always scanning the grid in the same order.

### Colored visualization and animation

The project can display a colored final grid and save an animated GIF of the simulation. Tumor cells are shown in red and immune cells in green, with color intensity reflecting tumor adaptation and immune learning.

### Typed, modular Python design

The codebase is split into small focused modules and uses type hints throughout, making the project easier to read, maintain, and extend.

## Current Limitations

This is a deliberately simplified model. It does not currently include, in particular:

- nutrient competition
- quiescent tumor states
- necrosis
- microenvironmental effects
- heterogeneous immune cell subtypes
- immune exhaustion

In addition, the update scheme is intentionally a simplified randomized sequential approximation rather than a fully synchronous biophysical simulation.

## Planned Future Extensions

Future releases may add features such as Jupyter notebook analysis. These extensions are intended to build on the current codebase while preserving its modular structure.

## Why This Project

This project demonstrates Python programming, scientific modeling, and clean software structure. It emphasizes:

- object-oriented design
- modular architecture
- typed Python code
- stochastic simulation methods
- biologically motivated abstractions
- simulation statistics and summary reporting
- readability and extensibility

It shows how scientific ideas can be translated into working code, how a multi-file Python project can be organized clearly, and how meaningful extensions can be incorporated.
