FROM python:3.14-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 TZ=America/Chicago

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates/ ./templates/

EXPOSE 5000
CMD ["python","-c","import threading\nfrom app import app, run_scheduler\n\nthreading.Thread(target=run_scheduler, daemon=True).start()\napp.run(host=\"0.0.0.0\", port=5000, use_reloader=False)"]
