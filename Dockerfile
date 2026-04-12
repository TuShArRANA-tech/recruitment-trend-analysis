FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (for Plotly/Kaleido if needed, though they usually run fine)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    software-properties-common \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy everything else
COPY . .

# Set environment variables for Streamlit on HF
ENV HOME=/tmp \
    XDG_CONFIG_HOME=/tmp \
    STREAMLIT_SERVER_PORT=7860 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Expose port 7860
EXPOSE 7860

# Command to run on container start
CMD ["streamlit", "run", "app.py", "--server.port=7860", "--server.address=0.0.0.0"]
