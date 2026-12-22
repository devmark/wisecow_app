#!/bin/bash

set -e

cd "$(dirname "$0")"


echo "Installing Python..."
sudo apt update
sudo apt install -y python3 python3-pip python3-venv


echo "Creating virtual environment..."
python3 -m venv venv


echo "Installing Python dependencies..."
venv/bin/pip install psutil requests

echo "Setup completed successfully!"