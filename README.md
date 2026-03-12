# EV Battery Health and Remaining Useful Life Prediction System

An AI/ML-based web application that predicts **EV battery health status and remaining useful life (RUL)** using battery sensor data such as voltage, current, temperature, and power.

## Features
- Battery health prediction (Good / Moderate / Degraded)
- Battery health score calculation
- Remaining Useful Life (RUL) prediction
- Interactive dashboard with graphs
- CSV upload support
- Docker container support
- Web application dashboard

## Project Overview

Electric vehicle batteries degrade over time, making it important to monitor battery health and predict remaining life.

This project uses **machine learning models** to analyze battery sensor data and predict:

- Battery health condition
  --Good
  --Moderate
  --Degraded
- Battery health score
- Remaining useful life (RUL)

The system processes battery sensor data and displays results in an **interactive dashboard** with visualizations.

## Tech Stack

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- Plotly
- Docker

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

The dashboard displays:

- Battery Health Status
- Battery Health Score
- Remaining Useful Life (RUL)
- Voltage graph
- Current graph
- Power graph
- Uploaded data table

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
- Cloud deployment (AWS / Render)