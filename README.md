# 🚗 Used Car Price Prediction

A Machine Learning application that predicts the resale price of used
cars based on car features using Python and regression algorithms.

**Live App:** Coming Soon\
**Dataset:** [Vehicle Dataset from CarDekho --
Kaggle](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho)

## Problem

Estimating the resale value of a used car can be difficult because
prices depend on several factors, such as brand, manufacturing year,
fuel type, kilometres driven and transmission.

This project uses Machine Learning to estimate the selling price of a
used car based on these features.

## Data

-   **Dataset:** CarDekho Vehicle Dataset
-   **File:** `Car details v3.csv`
-   **Target variable:** `selling_price`
-   **Input features:** Brand, year, fuel, `km_driven` and transmission
-   **Task:** Supervised Machine Learning -- Regression
-   **Source:** Kaggle

## What I Did

1.  Loaded and explored the CarDekho dataset.
2.  Checked the dataset and prepared the required columns.
3.  Extracted car brands from car names.
4.  Analyzed car prices using data visualization.
5.  Converted categorical features using One-Hot Encoding.
6.  Split the dataset into training and testing sets.
7.  Trained three regression models:
    -   Linear Regression
    -   Decision Tree Regressor
    -   Random Forest Regressor
8.  Evaluated the models using MAE, RMSE and R² score.
9.  Selected the best-performing model based on the evaluation results.
10. Developed a Streamlit application for car price prediction.

## Charts

Add your generated chart images to an `images` folder and use the exact
filenames below.

![Selling Price Distribution](images/01_selling_price.png)

![Car Year vs Selling Price](images/02_year_price.png)

![Correlation Heatmap](images/03_heatmap.png)

## Results

Replace the placeholders with the actual scores from your notebook.

  Model                        MAE         RMSE     R² Score
  ------------------- ------------ ------------ ------------
  Linear Regression     Add result   Add result   Add result
  Decision Tree         Add result   Add result   Add result
  Random Forest         Add result   Add result   Add result

**Best Model:** Add the model that achieved the best evaluation results.

![Model Comparison](images/04_model_comparison.png)

![Actual vs Predicted](images/05_actual_vs_predicted.png)

## My Findings

-   Manufacturing year can influence a car's resale price.
-   Brand and fuel type may also affect the estimated selling price.
-   Kilometres driven is an important feature to consider when
    estimating resale value.
-   Regression models can estimate used car prices from historical car
    data.

## App

The Streamlit application allows users to enter:

-   Car brand
-   Manufacturing year
-   Fuel type
-   Kilometres driven
-   Transmission type

The application displays the estimated resale price in Indian Rupees
(₹).

![Application Screenshot](images/app_screenshot.png)

## How to Run

Install the required libraries:

``` bash
pip install -r requirements.txt
```

Run the Streamlit application:

``` bash
python -m streamlit run mycarapp/carapp.py
```

## Files

-   `Used_Car_Price_Prediction.ipynb` -- Notebook for data loading,
    cleaning, visualization and model training.
-   `mycarapp/carapp.py` -- Streamlit application.
-   `mycarapp/car_price_model.pkl` -- Saved trained model.
-   `Car details v3.csv` -- CarDekho dataset.
-   `images/` -- Charts and application screenshot.
-   `requirements.txt` -- Required Python libraries.

## Tools

Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Streamlit and
Jupyter Notebook.

## Conclusion

This project demonstrates how Machine Learning can be used to estimate
used car resale prices. It compares different regression algorithms and
provides an interactive Streamlit application where users can enter car
details and obtain an estimated resale price.

## Future Enhancements

-   Include additional features such as mileage and engine capacity.
-   Experiment with additional regression algorithms.
-   Improve the model using more relevant data.
-   Deploy the application online.

## Author

**Adarsh**\
BCA -- Dr. B. B. Hegde College, Kundapura

AI/ML Project Training -- MSDC, School of IT Skills, 2026.
