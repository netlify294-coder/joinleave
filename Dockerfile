FROM python:3.12-slim

WORKDIR /app

# Install dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy bot code
COPY join_leave_delete_bot.py .

# Run the bot
CMD ["python", "join_leave_delete_bot.py"]
