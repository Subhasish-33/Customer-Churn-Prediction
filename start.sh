#!/bin/bash

# Start Backend
echo "Starting FastAPI Backend..."
source venv/bin/activate
python3 main.py &
BACKEND_PID=$!

# Start Frontend
echo "Starting React Frontend..."
cd frontend
npm run dev &
FRONTEND_PID=$!

function cleanup {
    echo "Stopping services..."
    kill $BACKEND_PID
    kill $FRONTEND_PID
    exit
}

trap cleanup SIGINT

wait
