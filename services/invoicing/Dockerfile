FROM python:3.12-slim
WORKDIR /work
COPY . /work
RUN pip install --no-cache-dir \
  -r /work/shared/requirements.txt \
  -r /work/services/invoicing/requirements.txt
ENV PYTHONPATH=/work/shared:/work/services/invoicing
WORKDIR /work/services/invoicing
EXPOSE 8002
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8002"]
