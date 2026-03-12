# EV Battery Health and Remaining Useful Life Prediction System

An AI/ML-based web application that predicts EV battery health status using battery sensor data such as voltage, current, temperature, and power.

## Features
- Battery health prediction
- Battery health score
- Interactive dashboard graphs
- CSV upload support

## Project Overview

This project predicts the health of an Electric Vehicle (EV) battery using machine learning.  
The system analyzes battery sensor data and classifies the battery health into three categories:

- Good
- Moderate
- Degraded

The application also provides a health score and interactive visualizations.

## Tech Stack

- Python
- Flask
- Scikit-Learn
- Pandas
- Plotly
- NumPy

## How to Run

1. Install dependencies:

pip install -r requirements.txt


2. Run the application:

python app.py


3. Open the browser and go to:

http://127.0.0.1:5000


4. Upload a CSV file with battery sensor data.

## Example Input Data

The CSV file should contain the following columns:

voltage, current, temperature, power


## Output

The system will display:

- Battery Health Status
- Battery Health Score
- Interactive graphs for voltage, current, and power

## Dashboard Preview

### Prediction Result
![Dashboard](images/dashboard_1.png)

### Graph Visualization
![Graphs](images/dashboard_2.png)

### Data Table
![Table](images/dashboard_3.png)


## Machine Learning Model

The project uses a Random Forest Classifier trained on battery cycle data.

Features used:
- Average Voltage
- Average Current
- Average Temperature
- Average Power

The model predicts the battery health state:
- Good
- Moderate
- Degraded

## Future Improvements

- Deep learning model for battery degradation prediction
- Real-time IoT battery monitoring
- Mobile dashboard for EV owners
- Predict remaining battery life