FROM python:3.14-slim
RUN pip install --no-cache-dir "paho-mqtt>=2.2,<3" "pyvmomi>=9.1,<10" "pyghmi>=1.6,<2" "PyYAML>=6.0.3,<7" "requests>=2.34,<3" pytest
