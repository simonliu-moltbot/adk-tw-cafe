FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose port for ADK Web UI
EXPOSE 8000

# Run ADK Web
# We point to the current directory where the package 'tw_cafe' is located
CMD ["adk", "web", "tw_cafe/agent.py", "--port", "8000", "--host", "0.0.0.0"]
