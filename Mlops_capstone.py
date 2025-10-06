import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression 
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder #OneHotEncoder is used to encode categorical data into numerical data.
from sklearn.impute import SimpleImputer #SimpleImputer is used to impute missing values in a dataset.
from sklearn.metrics import mean_squared_error, r2_score,accuracy_score,classification_report # RMS - root mean square error
import joblib
import logging #logging is used to log the messages in the file.
from fastapi import FastAPI #FastAPI is a Python web framework for building APIs.
import uvicorn #Uvicorn is a web server that can run FastAPI applications.
import os