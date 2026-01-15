Stock Market Data Service

A lightweight Python microservice that fetches stock market OHLCV data from Yahoo Finance, stores it locally using SQLite, and exposes REST APIs to retrieve both latest and historical market data.

This project demonstrates clean code practices, modular architecture, and production-ready design principles.

                Objective

To build a maintainable backend service that:

Fetches stock market data from Yahoo Finance

Stores data locally

Exposes APIs to serve latest and historical records

Follows clean architecture and testing best practices

            Features

Fetches OHLCV (Open, High, Low, Close, Volume) stock data

SQLite-based local storage

RESTful API endpoints

Clean layered architecture

Configurable and scalable

Unit-tested core logic

              Project Architecture
                 ┌──────────────┐
                 │   Client     │
                 │ (Browser /   │
                 │  Postman)    │
                 └──────┬───────┘
                        │
                        ▼
               ┌──────────────────┐
               │    Flask API     │
               │      app.py      │
               └──────┬───────────┘
                        │
        ┌───────────────┼────────────────┐
        ▼                               ▼
┌─────────────────┐          ┌──────────────────┐
│ Yahoo Finance   │          │ SQLite Database  │
│ yahoo_service.py│          │ storage/db.py    │
└─────────────────┘          └──────────────────┘

              API Endpoints
Method	Endpoint	Description
POST/GET	/fetch?ticker=TSLA	Fetch and store stock data
GET	/last	Returns the most recent stored data
GET	/history	Returns all stored stock records
GET	/fetch-multiple?tickers=AAPL,TSLA	Fetch & store multiple tickers at once

All responses are returned in JSON format.

🛠️ Setup Instructions
1. Clone the repository
git clone <your-repository-url>
cd stock-service

2. Install dependencies
pip install -r requirements.txt

3. Run the application
python app.py


The server will start at:

http://127.0.0.1:5000

          Run with Docker 
docker build -t stock-service .
docker run -p 5000:5000 stock-service

          Running Unit Tests
pytest

         Architectural Decisions
Design Choice	Reason
Layered architecture	Clear separation of concerns
SQLite database	Lightweight, portable and fast
Service layer	Isolates external API dependencies
Repository pattern	Clean database abstraction
Config file	Easy environment configuration
Unit tests	Ensures core logic reliability
           Scalability & Production Readiness

To scale this system:

Use FastAPI for async processing

Use PostgreSQL instead of SQLite

Introduce Redis caching

Add background workers for scheduled fetches

Implement API throttling and retry mechanisms

       Assumptions & Limitations

Yahoo Finance API is subject to rate limits

Not intended for real-time trading usage

SQLite not recommended for high concurrency

          Extension Questions  

1. How would this scale to handle 10 tickers concurrently?
By introducing asynchronous fetch workers and background task queues.

2. How would you avoid API rate limits?
Through caching, throttling, and scheduled batch processing.

3. First architectural improvement for production?
Migration to FastAPI, PostgreSQL, and Redis caching.

4. Trading-related pitfall?
Yahoo Finance data is delayed and should not be used for live trading decisions.

 Deliverables

Source code (Git repo preferred)

README with:

Setup + run instructions

Explanation of decisions & trade-offs

Assumptions & limitations

Optional bonus:

Dockerfile

ASCII architecture diagram

                 Conclusion

This project demonstrates clean backend architecture, API engineering best practices, and production-grade design.