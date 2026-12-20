FROM mcr.microsoft.com/playwright/python:v1.66.1-noble
RUN pip install --no-cache-dir playwright==1.66.1 requests "pyvmomi>=9.1,<10" PyYAML
