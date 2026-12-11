FROM python:3.13.3-alpine

# Set working directory
WORKDIR /usr/app

# Copy files
COPY requirements.txt /usr/app
COPY src/ /usr/app

# Install dependencies
RUN pip install -r requirements.txt

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Run python
ENTRYPOINT ["python","app.py"]