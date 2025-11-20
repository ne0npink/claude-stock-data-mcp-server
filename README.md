# DATA 24100 - Group 4 Project

## Project Goal
Our group will be working on a large software engineering project as a part of the DATA 24100 course. This is an ongoing project leading up to build up to our final API and backend.

## Repository Structure
The `/stock_app` contains all API endpoints and utility functions.

The `/stock_app/api` directory contains three versions of API routes (v1, v2, v3) organized by functionality:
- **v1**: Basic stock data queries (row count, unique stock counts)
- **v2**: Advanced stock data queries with date filtering
- **v3**: Account management and stock portfolio tracking with return calculations

The `/stock_app/data_utils` directory contains utility scripts and modules that handle data loading, database management, and schema operations. The `/stock_app/route_utils` directory contains authentication decorators and query utilities for each API version.

The raw files used in the repository can be all found [here](https://github.com/NickRoss/2025-Data-24100/tree/main/project_data).

## Environment Variable Requirements
- `DATA_241_API_KEY` must be set in the host environment and included in the header for any request sent to Flask.

## Database Schema
The application uses SQLite with three main tables:
- **stocks**: Historical stock market data (Symbol, Date, Open, High, Low, Close, Volume, market)
- **accounts**: User accounts (id, name)
- **stocks_owned**: Portfolio holdings (account_id, symbol, purchase_date, sale_date, number_of_shares)

## Branching Strategy
We use the Gitflow branching strategy. The `main` branch always contains production-ready code. Development branches are used for features and bug fixes. All code is merged into `main` via pull requests reviewed by at least one other group member.

## How to Run the Code
This repository uses Make to automate building and running the Docker image.

### Docker Commands
- Build the Docker image: `make build`
- Run in interactive mode: `make interactive`
- Run Jupyter notebook server: `make notebook`
- Run the Flask API server: `make flask`
- Run tests with coverage: `make tests`
- Run API documentation server: `make autodocs`

### Database Management Commands
- Create a new SQLite database with all tables: `make db_create`
- Load stock data from zip files into the database: `make db_load`
- Remove the database: `make db_rm`
- Wipe existing database, create new, and load data: `make db_clean`
- Clear accounts and stocks_owned tables only: `make db_clean_account`
- Open database in interactive SQLite mode: `make db_interactive`

**Note**: Loading the database may take several minutes due to the large volume of historical stock data.

## Testing
The project uses pytest for testing. Tests are located in the `/test` directory and cover all API endpoints across v1, v2, and v3.

### Running Tests
- Run all tests with coverage: `make tests`
- Ensure `DATA_241_API_KEY` environment variable is set before running tests
- Tests require the database to be created and loaded with stock data

**Note**: The `make tests` command runs pytest inside Docker with coverage reporting. All API endpoint tests require a valid API key to be set in the environment.

## API Endpoints

### Authentication
All API endpoints require the `DATA-241-API-KEY` header matching the `DATA_241_API_KEY` environment variable.

### v3 API Endpoints (Latest)
Base URL: `/api/v3`

#### Account Management
- `GET /accounts` - List all accounts
- `POST /accounts` - Create new account (body: `{name: str}`)
- `DELETE /accounts` - Delete account and holdings (body: `{account_id: int}`)
- `GET /accounts/<int>` - Get account details with stock holdings
- `GET /accounts/return/<int>` - Calculate nominal return for an account

#### Stock Holdings
- `GET /stocks/<symbol>` - Get all holdings for a stock symbol across accounts
- `POST /stocks` - Add stock holding (body: `{account_id, symbol, purchase_date, sale_date, number_of_shares}`)
- `DELETE /stocks` - Remove stock holding (body: same as POST)

## Code Quality
The project uses:
- **Ruff** for linting and formatting
- **Pre-commit hooks** for automated code quality checks
- **Type hints** for better code documentation
- **DRY principles** with helper functions to reduce duplication

##  Group Members
| Name | GitHub Handle |
| :--- | :--- |
| Minjae Joh | @mjayjoh |
| Saahil Chaddha | @schaddha05 |
| Ari Goldberg | @Arigoldberg8 |
| Nicholas Emerton| @ne0npink |