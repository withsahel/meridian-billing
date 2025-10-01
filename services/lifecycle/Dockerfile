FROM python:3.12-slim
WORKDIR /work
COPY . /work
RUN pip install --no-cache-dir \
  -r /work/shared/requirements.txt \
  -r /work/services/lifecycle/requirements.txt
ENV PYTHONPATH=/work/shared:/work/services/lifecycle
WORKDIR /work/services/lifecycle
EXPOSE 8005
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8005"]
