FROM python:3.12-slim
WORKDIR /work
COPY . /work
RUN pip install --no-cache-dir \
  -r /work/shared/requirements.txt \
  -r /work/services/contracts/requirements.txt
ENV PYTHONPATH=/work/shared:/work/services/contracts
WORKDIR /work/services/contracts
EXPOSE 8003
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8003"]
