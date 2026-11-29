FROM python:3.14-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 TZ=America/Chicago 
# Gave the scheduler a Central Timezone default so a saved 7:30 AM wake time is interpreted as Central Time in Docker.

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
# Keeps personal settings and remainder history out of the build context. Docker can then mount them at runtime. 

COPY app.py .
COPY templates/ ./templates/

EXPOSE 5000
CMD ["python","-c","import threading\nfrom app import app, run_scheduler\n\nthreading.Thread(target=run_scheduler, daemon=True).start()\napp.run(host=\"0.0.0.0\", port=5000, use_reloader=False)"]
# Start the scheduler explicitly in the CMD because importing the app skips the app.py's main block, which is where the scheduler is started.