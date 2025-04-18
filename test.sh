#!/bin/bash

# Activate existing environment
echo "Activating htr_1 environment..."
source htr_1/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# Download and prepare data
echo "Downloading and preparing data..."
python scripts/download_data.py

# Run DLA experiments
echo "Running DLA experiments..."
echo "Running lines experiment..."
python scripts/run_lines_experiment.py