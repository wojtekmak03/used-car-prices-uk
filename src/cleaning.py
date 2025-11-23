import pandas as pd
import numpy as np

def remove_L(engine):
    try:
        return float(str(engine).replace("L", ""))
    except:
        return np.nan

def remove_Euro(emission_class):
    try:
        return int(str(emission_class).replace("Euro", ""))
    except:
        return np.nan

def car_year(registration_year):
    return 2023 - int(registration_year)

def clean_data(df):
    df = df.copy()
    del df['Unnamed: 0']
    df = df.drop_duplicates()

    df['Emission Class'] = df['Emission Class'].apply(remove_Euro)
    df['Engine'] = df['Engine'].apply(remove_L)
    df['car_age'] = df['Registration_Year'].apply(car_year)


    df['Mileage(km)'] = df['Mileage(miles)'] * 1.609344


    df = df.drop(columns=['Mileage(miles)', 'Registration_Year'], errors='ignore')

    return df


