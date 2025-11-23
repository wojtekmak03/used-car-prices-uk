import pandas as pd
import numpy as np
from cleaning import remove_L, remove_Euro, car_year, clean_data

def test_remove_L():
    assert remove_L("2.0L") == 2.0
    assert remove_L("1.6") == 1.6
    assert np.isnan(remove_L(None))

def test_remove_Euro():
    assert remove_Euro("Euro6") == 6
    assert remove_Euro("Euro 5") is np.nan or remove_Euro("Euro 5") == 5
    assert np.isnan(remove_Euro(None))

def test_car_year():
    assert car_year(2020) == 3
    assert car_year(2010) == 13

def test_clean_data_structure():
    df = pd.DataFrame({
        'Unnamed: 0': [1, 2],
        'Mileage(miles)': [10000, 20000],
        'Registration_Year': [2015, 2018],
        'Emission Class': ['Euro5', 'Euro6'],
        'Engine': ['2.0L', '1.6L'],
        'Price': [5000, 7000]
    })

    cleaned = clean_data(df)

    # the index column must be deleted
    assert 'Unnamed: 0' not in cleaned.columns

    # conversion of kilometers
    assert 'Mileage(km)' in cleaned.columns
    assert cleaned['Mileage(km)'].iloc[0] == 10000 * 1.609344
    assert cleaned['Mileage(km)'].iloc[1] == 20000 * 1.609344

    # car_age should appear
    assert 'car_age' in cleaned.columns
    assert cleaned.shape[0] == 2  # liczba wierszy bez zmian tu

def test_clean_data_duplicates():
    df = pd.DataFrame({
        'Unnamed: 0': [1, 2],
        'Mileage(miles)': [10000, 10000],
        'Registration_Year': [2015, 2015],
        'Emission Class': ['Euro5', 'Euro5'],
        'Engine': ['2.0L', '2.0L'],
        'Price': [5000, 5000]
    })

    cleaned = clean_data(df)

    # duplicate should be deleted
    assert cleaned.shape[0] == 1
