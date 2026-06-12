# House Price Prediction using Linear Regression

This is my **first hands-dirty project in Machine Learning**. It is a simple beginner-friendly ML script that uses Linear Regression to predict the price of a house based on two features: square footage and number of bedrooms.

## Overview

The script:

- Reads housing data from a `data.csv` file
- Selects `square_feet` and `num_bedrooms` as input features
- Uses `price` as the target variable
- Trains a Linear Regression model using `scikit-learn`
- Predicts the price of a new house with:
  - `2500` square feet
  - `4` bedrooms

## Tech Stack

- Python
- Pandas
- Scikit-learn

## Project Structure

```bash
.
├── data.csv
└── predict_price.py
```

## Dataset Format

The `data.csv` file should contain the following columns:

| square_feet | num_bedrooms | price |
|------------|--------------|-------|
| 1500 | 3 | 300000 |
| 2000 | 4 | 450000 |
| 1200 | 2 | 220000 |

## Code Explanation

### 1. Import libraries
The script imports:

- `pandas` for reading and handling CSV data
- `LinearRegression` from `sklearn.linear_model` for training the ML model

### 2. Load dataset
It tries to read the `data.csv` file. If the file is missing, it prints an error message and exits.

### 3. Define features and target

- Features: `square_feet`, `num_bedrooms`
- Target: `price`

### 4. Train the model
A Linear Regression model is created and trained using the dataset.

### 5. Make prediction
The script predicts the price for a new house with:

```python
[2500, 4]
```

## How to Run

1. Make sure Python is installed.
2. Install the required libraries:

```bash
pip install pandas scikit-learn
```

3. Keep `data.csv` in the same folder as the script.
4. Run the Python file:

```bash
python predict_price.py
```

## Example Output

```bash
model trained successfully!
Features of the new house:[2500    4]
Predicted price: $500,000.00
```

> Note: The predicted value will change depending on the dataset used.

## Why this project matters

This project is a small but important step into Machine Learning because it covers the basic ML workflow:

- Loading data
- Choosing features
- Training a model
- Making predictions

It is a great starting point for understanding how real-world prediction systems work.

## Future Improvements

Some ideas to improve this project:

- Add more features like location, number of bathrooms, and age of house
- Split the dataset into training and testing sets
- Measure model accuracy
- Take user input from the terminal
- Save and reuse the trained model

## Learning Note

This project marks my first practical step into ML — not just reading concepts, but actually building and running a prediction model with Python.

## License

This project is open for learning and educational use.
