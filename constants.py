# constants.py

# --- Simulation control ---

# Total number of simulation timesteps
STEPS = 100
# Print the grid every N timesteps
PRINT_INTERVAL = 10
# Random seed for reproducible runs; use None for a fresh random run
RANDOM_SEED = 42

# --- Visualization ---

# Show a colored final grid after the simulation ends
ENABLE_VISUALIZATION = True
# Save an animated GIF of the simulation
SAVE_ANIMATION = True
# Collect one animation frame every N timesteps
ANIMATION_INTERVAL = 1
# Output filename for the animation
ANIMATION_FILENAME = "tumor_immune_simulation.gif"

# --- Data export ---

# Save simulation statistics as CSV files after the run
SAVE_CSV = True
# Output filename for timestep-by-timestep statistics
TIME_SERIES_CSV_FILENAME = "simulation_time_series.csv"
# Output filename for the final summary
SUMMARY_CSV_FILENAME = "simulation_summary.csv"

# --- Treatment protocol ---

# Enable scheduled cytotoxic treatment pulses
TREATMENT_ENABLED = True
# First timestep at which treatment can become active
TREATMENT_START_STEP = 20
# Number of timesteps between treatment pulses
TREATMENT_INTERVAL = 10
# Number of timesteps each treatment pulse remains active
TREATMENT_DURATION = 3
# Additional tumor death probability during active treatment
# Recommended range: 0.01 to 0.05
TREATMENT_TUMOR_DEATH_BOOST = 0.02

# --- Grid geometry ---

# Side length of the square grid
GRID_SIZE = 20

# --- Initial seeding ---

# Radius of the initial circular tumor at the grid center
INITIAL_TUMOR_RADIUS = 5
# Number of immune cells placed randomly at the start
INITIAL_IMMUNE_CELLS = 3

# --- Tumor baseline behavior ---

# Baseline probability of tumor cell division per timestep
TUMOR_DIVISION_PROBABILITY = 0.01
# Baseline probability of spontaneous tumor cell death per timestep
# Recommended divisor range: 3 to 10
TUMOR_DEATH_PROBABILITY = TUMOR_DIVISION_PROBABILITY / 5

# --- Tumor adaptation after surviving an immune attack ---

# Increase in division boost after a failed immune attack
TUMOR_DIVISION_BOOST_INCREMENT = 0.1
# Upper limit on tumor division boost
MAX_TUMOR_DIVISION_BOOST = 1.0
# Increase in death resistance after a failed immune attack
TUMOR_DEATH_RESISTANCE_INCREMENT = 0.1
# Upper limit on tumor death resistance
MAX_TUMOR_DEATH_RESISTANCE = 0.9

# --- Immune baseline behavior ---

# Baseline probability that an immune cell kills a neighboring tumor cell
# Recommended multiplier range: 10 to 30
IMMUNE_ATTACK_PROBABILITY = TUMOR_DIVISION_PROBABILITY * 20
# Probability that an immune cell clones itself after a successful attack
# Recommended divisor range: 3 to 10
IMMUNE_CLONE_PROBABILITY = IMMUNE_ATTACK_PROBABILITY / 5

# --- Immune learning ---

# Increase in immune learning after a successful attack
IMMUNE_LEARNING_INCREMENT = 0.15
# Upper limit on immune learning
MAX_IMMUNE_LEARNING = 1.0
# Decrease in immune learning after a failed attack
IMMUNE_LEARNING_DECREMENT = 0.05
