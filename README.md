# DATA 24100 - Group 4 Project

## Project Goal
Our group will be working on a large software engineering project as a part of the DATA 24100 course. This is an ongoing projct leading up to build up to our final API and backend.

## Repository Structure
The `/stock_app` contains all API endpoint and utility functions.

The `/data_utils` directory contains utility scripts and modules that handles data loading and processing. The `/route_utils` directory contains decorators including API authentication capabilities.

The raw files used in the repository can be all found [here](https://github.com/NickRoss/2025-Data-24100/tree/main/project_data).

## Environment Variable Requirements
`DATA_241_API_KEY` has to be set up in the host environment and be included in the header for any request sent to Flask.
`RAW_DATA_DIR` has to include the path information to the raw data files (.zip files) in the host environment.

## Branching Strategy
We will be using the Gitflow branching strategy. The `main` branch will always contain production-ready code. Other branches will be used for development and feature additions. All code will be merged into the `main` branch via pull requests, which will be reviewed by at least one other group member.

## How to run the code
This repository makes used of Make to automate the building and running of the docker image.
- To build the docker image, please type in: `make build`
- To run the docker image in interactive mode, please type in: `make interactive`
- To run the dokcer image in jupyter notebook mode, please type in: `make notebook`
- To run the flask app, please type in: `make flask`

The following are make commands for SQLite databse control.
- To create a new SQLite database, please type in : `make db_create`
- To load data from the zipped files into preexisting database, please type in: `make db_load`
- To remove the database, please type in `make db_rm`
- To wipe any preexisting database, create new, and load the database, please type in: `make db_clean`
- To open the database in interactive mode, please type in : `db_interactive`

It make take some time to load the database.

##  Group Members
| Name | GitHub Handle |
| :--- | :--- |
| Minjae Joh | @mjayjoh |
| Nicholas | @ne0npink |
| Saahil Chaddha | @schaddha05 |
| Ari Goldberg | @Arigoldberg8 |