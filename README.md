# Wake-Up-Text-Bot

Wake-Up-Text-Bot sends your phone a wake-up reason and a motivational quote at the time you set. It sends another notification about once a minute until you click **I’m up** or it reaches 10 notifications that day.

> Using words can motivate users more than a simple alarm

## The Problem

A regular alarm is easy to dismiss before you’ve actually gotten out of bed. Wake-Up-Text-Bot puts your own reason for getting up in front of you when your alarm goes off. If you dismiss the alert, the app keeps nudging you until you confirm you’re up or it reaches the daily limit.

## How It Works

1. The home form saves your wake time, reason, quote category, and ntfy topic to `settings.json`.
2. The scheduler checks `settings.json` and `state.json` every 30 seconds. Once the wake time is reached, it chooses an unused quote and sends it with your reason through ntfy.
3. After each successful send, the scheduler updates the daily count, last send time, and quote history in `state.json`. It sends another nudge about every minute, up to 10 notifications per day.
4. Clicking **I’m up** saves today’s confirmation in `state.json`. The scheduler skips the remaining reminders for that day.

![System diagram showing the Flask form, scheduler, ntfy delivery, and the settings and state files](Systems_Diagram.drawio.png)

## Tech Stack

| Category | Technology |
| --- | --- |
| Language | Python 3.14 |
| Libraries | Flask, requests |
| External tools | ntfy, Docker |
| Data storage | `settings.json` for wake-up preferences and `state.json` for daily reminders, sent quotes, and confirmation |

## Setup

### Run locally

From the project folder, use Python 3.14 to create a virtual environment and install the dependencies.

```sh
python3.14 -m venv venv
./venv/bin/python -m pip install -r requirements.txt
./venv/bin/python app.py
```

Open [http://127.0.0.1:5000/home](http://127.0.0.1:5000/home). Leave Flask running so the scheduler can check the wake time. Local runs use your computer’s time zone.

### Run in Docker

Start Docker Desktop. If you do not have a `settings.json` yet, follow **Run locally** and **Set up ntfy** once, then submit the completed form to create it. Stop the local Flask process with **Ctrl+C** before starting the container so only one scheduler runs.

From the project folder, initialize `state.json` if needed, then build and run the image.

```sh
test -f state.json || printf '{}\n' > state.json
docker build -t wake-up-bot .
docker run -p 5001:5000 \
  -v "$PWD/settings.json:/app/settings.json" \
  -v "$PWD/state.json:/app/state.json" \
  wake-up-bot
```

Open [http://127.0.0.1:5001/home](http://127.0.0.1:5001/home). The mounts keep changes to both JSON files in your project folder. The image uses `America/Chicago` by default. Pass `--env TZ=America/New_York` before the image name to use another time zone.

### Set up ntfy

1. Install the [ntfy mobile app](https://docs.ntfy.sh/subscribe/phone/) and allow notifications.
2. Subscribe to a unique topic. Use `https://ntfy.sh` as the service URL.
3. In the website’s **Ntfy Topic** field, enter the same topic name by itself. Set a wake time, wake-up reason, and quote category such as `motivational` or `funny`, then click **Submit Form**.
4. To test, set the wake time a few minutes ahead and keep the app running. When the notification arrives, click **I’m up** on the website to stop the remaining reminders for today.

### Example run

| Form field | Example input |
| --- | --- |
| Wake Up Time | 7:30 AM |
| Wake Up Reason | Get up early to finish my Calc III practice. |
| Quote Choice | `funny` |
| Ntfy Topic | `wake-up-demo-q7r4m2` (example only) |

At the first scheduler check after 7:30 AM, the phone receives a message like this.

> Get up early to finish my Calc III practice.
>
> Your pillow has had eight hours to make its case. The court has ruled in favor of pants.

The quote is selected at random. If you leave the reminder running, the next notification uses a different quote. Click **I’m up** to end the reminders for today.

## Roadmap

- [x] Render the home page with Flask templates.
- [x] Save wake-up preferences to `settings.json`.
- [x] Pick quotes by category and send the wake-up message through ntfy.
- [x] Run the scheduler and persist daily reminder state across restarts.
- [x] Nudge about every minute, cap reminders at 10, and stop when the user clicks **I’m up**.
- [x] Schedule quadrant — Prevent repeat quotes during the same day.
- [x] Containerize the app with Docker and document setup.
- [ ] Add a test-notification button.
- [ ] Display today’s reminder count and confirmation status on the home page.

## Demo

[Watch the Wake-Up-Text-Bot demo on YouTube](https://youtu.be/-9s8gfVukTo)
