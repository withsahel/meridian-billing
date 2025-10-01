FROM python:3.12-slim
WORKDIR /work
COPY . /work
RUN pip install --no-cache-dir \
  -r /work/shared/requirements.txt \
  -r /work/services/subscriptions/requirements.txt
ENV PYTHONPATH=/work/shared:/work/services/subscriptions
WORKDIR /work/services/subscriptions
EXPOSE 8001
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
