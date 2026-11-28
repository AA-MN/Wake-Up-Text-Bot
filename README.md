# Wake-Up-Text-Bot

Wake-Up-Text-Bot sends your phone a wake-up reason and a motivational quote at the time you set. It sends another notification about once a minute until you click **I’m up** or it reaches 10 notifications that day.

> Words can cut deeper than a knife.

## Run locally

From the project folder, use Python 3.14 to create a virtual environment and install the dependencies.

```sh
python3.14 -m venv venv
./venv/bin/python -m pip install -r requirements.txt
./venv/bin/python app.py
```

Open [http://127.0.0.1:5000/home](http://127.0.0.1:5000/home). Leave Flask running so the scheduler can check the wake time. Local runs use your computer’s time zone.

## Run in Docker

Start Docker Desktop, then build and run the image from the project folder.

```sh
docker build -t wake-up-bot .
docker run --rm -p 127.0.0.1:5001:5000 \
  --mount type=volume,source=wake-up-bot-data,target=/data \
  --workdir /data --env PYTHONPATH=/app \
  wake-up-bot
```

Open [http://127.0.0.1:5001/home](http://127.0.0.1:5001/home). The `wake-up-bot-data` volume keeps Docker’s settings and notification history between runs. Configure the form on your first Docker run. The image uses `America/Chicago` by default. Pass `--env TZ=America/New_York` before the image name to use another time zone.

## Set up ntfy

1. Install the [ntfy mobile app](https://docs.ntfy.sh/subscribe/phone/) and allow notifications.
2. Subscribe to a unique topic. Use `https://ntfy.sh` as the service URL.
3. In the website’s **Ntfy Topic** field, enter the same topic name by itself. Set a wake time, wake-up reason, and quote category such as `motivational` or `funny`, then click **Submit Form**.
4. To test, set the wake time a few minutes ahead and keep the app running. When the notification arrives, click **I’m up** on the website to stop the remaining reminders for today.
