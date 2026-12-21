FROM python:3.12-slim
USER root
RUN pip install flask requests
WORKDIR /workspace
CMD ["python", "main.py"]
