FROM python:3.12-slim
WORKDIR /work
COPY . /work
RUN pip install --no-cache-dir \
  -r /work/shared/requirements.txt \
  -r /work/services/tax/requirements.txt
ENV PYTHONPATH=/work/shared:/work/services/tax
WORKDIR /work/services/tax
EXPOSE 8004
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8004"]
