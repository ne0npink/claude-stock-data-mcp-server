# DATA 24100 - Group 4 Project

## Project Goal
Our group will be working on a large software engineering project as a part of the DATA 24100 course. This is an ongoing projct leading up to build up to our final API and backend.

## Repository Structure
All data files can be foundin the `/data` directory. The `/utils` directory contains utility scripts and modules that support the main application. These utilities include data processing functions, helper functions, and other reusable code components that facilitate the development and maintenance of the project.

The raw files used in the repository can be all found [here](https://github.com/NickRoss/2025-Data-24100/tree/main/project_data).

`NASDAQ_2019.zip` and `NYSE_2019.zip` are the two datasets required for full functionality.

## Branching Strategy
We will be using the Gitflow branching strategy. The `main` branch will always contain production-ready code. Other branches will be used for development and feature additions. All code will be merged into the `main` branch via pull requests, which will be reviewed by at least one other group member.

## How to run the code
This repository makes used of Make to automate the building and running of the docker image.
- To build the docker image, please type in: `make build`
- To run the docker image in interactive mode, please type in: `make interactive`
- To run the dokcer image in jupyter notebook mode, please type in: `make notebook`
- To run the flask app, please type in: `make flask`

Alternatively, you can also build and run the docker image manually using the following commands.
 `docker build . -t data241`

Note that the image name in the above command is `data241`.

To run the image type in the following: `docker run -t data241`

as you can see we are running the data241 image.

##  Group Members
| Name | GitHub Handle |
| :--- | :--- |
| Minjae Joh | @mjayjoh |
| Nicholas | @ne0npink |
| Saahil Chaddha | @schaddha05 |
| Ari Goldberg | @Arigoldberg8 |