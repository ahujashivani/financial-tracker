#!/bin/bash

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | xargs)
fi

# Start the FastAPI application
python -m uvicorn app:app --host 0.0.0.0 --port ${PORT:-3000} --reload
