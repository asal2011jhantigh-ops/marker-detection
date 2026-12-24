# Marker Detection

A Python project for detecting and locating a marker in an image.

## Overview

This project divides an image into small blocks and analyzes each block to find the area with the highest concentration of red pixels.

The block with the highest number of detected red pixels is identified as the marker location and highlighted with a border.

## Requirements

- Python
- NumPy
- Matplotlib
- Pillow

## Installation

Install the required libraries:

```bash
pip install numpy matplotlib pillow
```

## Usage

Set the path to your image in the Python file and run:

```bash
python marker-detection.py
```

The program analyzes the image, detects the marker, and displays its location.

## Features

- Image-based marker detection
- Block-based image analysis
- Red pixel detection
- Marker location detection
- Visual highlighting of the detected marker
