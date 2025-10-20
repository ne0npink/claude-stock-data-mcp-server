# About /utils Directory
This directory contains utility scripts and modules that support the main application. 

data.py - This module includes functions for loading and processing stock data from the provided datasets. It contains functions to read CSV files, clean data, and perform basic analyses such as counting unique stocks by market.

auth.py - This module handles API key authentication for the Flask application. It includes decorators to protect endpoints and ensure that only requests with valid API keys can access certain resources.
