# Cache Simulator Project

This repository contains code and configuration files for simulating CPU cache architectures using [gem5](https://www.gem5.org/). The project explores various cache structures, including direct-mapped and set-associative caches, as well as multi-level cache hierarchies. It is designed for coursework and experimentation, particularly with matrix multiplication workloads.

## Project Structure

- **proj_2/**: Contains the main simulation scripts, cache models, and analysis utilities.
  - `caches.py`: Cache class definitions for L1 and L2 caches.
  - `part1.py`, `part2.py`, `part3_1.py`, `part3_2.py`, `part4.py`, `two_level.py`: Different simulation setups for various cache configurations.
  - `graphs.py`: Script for generating performance graphs from simulation output.
- **Dockerfile** & **docker-compose.yml**: Provide a reproducible environment for running gem5 and related utilities.

## Requirements

- [gem5](https://www.gem5.org/) (the repository assumes a Docker-based install for ease of use)
- Python 3 with common scientific packages (`matplotlib`, etc.)
- Docker (for containerized builds)

## Setup and Usage

### Using Docker

```bash
# Build the Docker image
docker-compose build

# Start the container
docker-compose up -d

# Access the container
docker exec -it cs429_gem5 bash
```

### Running Simulations

Each simulation part can be run from within the Docker container. For example:

```bash
cd proj_2
python3 part1.py
```

You can adjust cache parameters and the simulation binary as needed by modifying the script arguments or code.

### Generating Graphs

After running simulations and collecting results, use:

```bash
python3 graphs.py --help
```

for options to plot cache performance metrics.
