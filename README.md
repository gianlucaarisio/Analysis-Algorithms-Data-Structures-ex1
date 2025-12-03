# Analysis Algorithms Data Structures - Exercise 1

A Python-based performance analysis tool for hybrid sorting algorithms, specifically analyzing the behavior of Selection Sort combined with Quick Sort at various threshold values.

## 📊 Overview

This project generates performance visualizations for a hybrid sorting algorithm implementation. It plots execution times across different data types (integers, floats, strings) at various threshold values (k) to identify optimal switching points between sorting algorithms.

## 🎯 Features

- **Performance Visualization**: Generates high-quality plots showing execution time vs. threshold values
- **Multiple Data Types**: Analyzes performance across:
  - `uint64_t` integers (ID)
  - `float` values (FIELD1)
  - `int64_t` integers (FIELD2)
  - String data (FIELD3)
- **Professional Output**: Creates publication-ready graphs at 200 DPI resolution
- **Docker Support**: Fully containerized for reproducible results

## 📁 Project Structure

```
.
├── Dockerfile           # Container configuration
├── requirements.txt     # Python dependencies
├── src/
│   └── main.py         # Main analysis script
└── README.md           # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.14 or higher
- pip package manager

Or alternatively:
- Docker

### Installation

#### Local Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd "Analysis Algorithms Data Structures - ex1"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the analysis:
```bash
python src/main.py
```

#### Docker Setup

1. Build the Docker image:
```bash
docker build -t hybrid-sort-analysis .
```

2. Run the container:
```bash
docker run -v $(pwd):/app hybrid-sort-analysis
```

The generated graph will be saved as `grafico_performance_ibrido.png` in the current directory.

## 📦 Dependencies

- **matplotlib** (>=3.8.0): Data visualization
- **pandas** (>=2.1.0): Data manipulation and analysis
- **numpy** (>=1.26.0): Numerical computing

## 📈 Output

The script generates a performance graph showing:
- **X-axis**: Threshold values (k): 0, 10, 50, 100, 500, 1000, 5000, 10000, 1000000
- **Y-axis**: Execution time in seconds
- **Series**: Four different data types with distinct colors and markers
- **Format**: High-resolution PNG (200 DPI)

## 🔬 Analysis Details

The visualization uses:
- Discrete X-axis positions for non-linear k values
- Professional color palette for accessibility
- Grid overlay for easier reading
- Horizontal legend below the plot
- Automatic handling of missing data (N/D values)

## 📝 License

This project is part of an academic exercise for Analysis of Algorithms and Data Structures.

## 👤 Author

Gianluca Arisio

## 📅 Date

December 2025
