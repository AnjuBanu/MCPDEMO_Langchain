#!/bin/bash

# Make sure we're in the right directory
cd /Users/anjumbanuismail/Desktop/STUDY/MCP/MCPDEMO_Langchain

# Check if GROQ_API_KEY is set
if [ -z "$GROQ_API_KEY" ]; then
    echo "ERROR: GROQ_API_KEY environment variable is not set"
    echo "Please set it with: export GROQ_API_KEY=your_key_here"
    exit 1
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Starting weather server in background..."
python3 weatherserver.py &
WEATHER_PID=$!

# Wait a moment for the server to start
sleep 3

echo "Starting client..."
python3 client.py

# Clean up
echo "Stopping weather server..."
kill $WEATHER_PID 2>/dev/null
