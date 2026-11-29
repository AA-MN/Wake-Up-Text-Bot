import random
import requests
import threading
import time
from datetime import datetime
from flask import Flask, redirect, render_template, request, url_for
import json, os
app = Flask(__name__)

posts = [

    {
        'author': 'Anand',
        'title': 'Wake Up Text Bot',
        'content': 'This is a wake up text bot that sends a text to yourself to wake up in the morning',
        'date_posted': 'November 06, 2026'
    },

    {
        'author': 'Anand',
        'title': 'Wake Up Text Bot',
        'content': 'This is a wake up text bot that sends a text to yourself to wake up in the morning',
        'date_posted': 'November 06, 2026'
    }
]



QUOTE_TYPES = [
    "motivational",
    "tough_love",
    "funny",
    "competitive",
    "consequences",
    "future_you",
    "short_commands",
    "personal",
    "cinematic",
    "calm_but_firm",
]

def pick_quote(quote_preference, used_quotes=()):
    quotes = {
        "motivational": [
            "You’ve kept bigger promises than this. Keep the one you made when you set the alarm.",
            "Give yourself something to be proud of before you even check the time.",
            "The first win of the day is still available. Put your feet on the floor and take it.",
            "Every time you get up when you said you would, your next promise gets a little easier to believe.",
            "The work you’re proudest of started with an ordinary morning. This one counts too.",
            "Stand up while you’re still tempted to stay down. That’s the part worth being proud of.",
            "You can build some momentum before the sun finishes coming up.",
            "You chose what mattered last night. Give it the morning you promised.",
            "Imagine saying, ‘I actually got up on the first alarm today.’ Go make that true.",
            "You’ve had days that surprised you. Give this one a chance to start.",
        ],
        "tough_love": [
            "You heard the alarm. The rest of this is a negotiation you started.",
            "You knew the bed would be warm when you set the alarm. That information is already priced in.",
            "If you’re awake enough to calculate how late you can leave, you’re awake enough to stand.",
            "You told yourself five more minutes yesterday. How’d that work out?",
            "Call it what it is. You’re trading something you planned for something that feels good for five minutes.",
            "Quit asking the pillow to approve your schedule.",
            "You can spend another minute defending the decision or use it to get dressed.",
            "You set three alarms because you expected this argument. Prove the first one was enough.",
            "You already know your best excuse. Get up before you hear the whole speech.",
            "You’ve reviewed the evidence. The bed is comfortable. Stand up anyway.",
        ],
        "funny": [
            "Your pillow has had eight hours to make its case. The court has ruled in favor of pants.",
            "You’ve refreshed the clock three times. Unfortunately, the morning patch is still live.",
            "Get up. Your alarm has played its entire set and would like to go home.",
            "Java threw an `OutOfBedException`. The only available fix is standing up.",
            "Your blanket would like to extend your lease. Check the rent. It’s your morning.",
            "Congratulations on clearing the tutorial. The next objective is to locate a sock.",
            "You’re one snooze away from brushing your teeth at competitive speed.",
            "Nobody has ever locked in horizontally under a comforter with one eye open.",
            "Your bed has excellent reviews. Your attendance record would like a word.",
            "Stand up before your Apple Watch files a missing-person report on your legs.",
        ],
        "competitive": [
            "Somebody wants the same internship you do. By breakfast, they’ll have a better answer to ‘What have you built?’",
            "While you’re bargaining for another ten minutes, someone in your class is working through the example you both missed.",
            "You wanted an edge. A quiet hour while campus is still asleep is sitting right there.",
            "Picture the other candidate telling you they practiced every morning. Make that your story.",
            "Someone with your exact schedule is finding twenty minutes to get better. The next twenty are yours.",
            "When the interviewer asks what you shipped, you’ll want a story that started on a morning like this.",
            "If you want to catch the person ahead of you, put in the rep they expect you to skip.",
            "Your competition can have the same classes and the same résumé template. Give yourself better work to put on it.",
            "Win the hour that most people give away without thinking.",
            "You can show up hoping the question is easy, or get up and practice the hard one.",
        ],
        "consequences": [
            "Five more minutes in bed can turn the walk to class into a sprint with an untied shoe.",
            "Snooze again and breakfast becomes whatever you can eat while putting on a backpack.",
            "The deadline stays at 11:59. The only number you’re changing is how many hours you have left.",
            "Give away the morning and the assignment gets whatever’s left of you at midnight.",
            "You know that feeling when you wake up, check the time, and your stomach drops? You can skip that part today.",
            "The first ten seconds out of bed are cold. The next forty minutes of rushing are worse.",
            "If you hit snooze, name the thing you’re taking off the morning schedule. Say it out loud.",
            "You can get up with time to look for your charger, or spend the lecture watching your battery drop.",
            "That bus leaves at the same time even if your last alarm sounded like a suggestion.",
            "Your reward for another snooze is getting out of the same bed under more pressure.",
        ],
        "future_you": [
            "At 9 p.m., you’ll know exactly what you wish you’d done with this hour. Do it while it’s still here.",
            "Give tonight’s version of you a finished assignment and permission to close the laptop.",
            "Monday-you would love to open the project and find that the annoying part already works.",
            "Picture walking into the exam and recognizing the problem you practiced this morning. Go earn that feeling.",
            "Give yourself one evening this week where the gym is already done and dinner gets your full attention.",
            "Six months from now, you’ll be glad there’s a demo link in that application. Start the part you can show.",
            "Do the boring setup now so tomorrow you can sit down and actually write code.",
            "Your lunch-break self deserves to eat lunch without an open homework tab.",
            "Make one decision this morning that you’ll be grateful you made when the day gets busy.",
            "Imagine telling your half-asleep self, ‘We got it done before class.’ Give yourself that ending.",
        ],
        "short_commands": [
            "Feet down. Stand up.",
            "Blanket off. Lights on.",
            "Count down from three. Move on one.",
            "Turn off the alarm standing.",
            "Put the phone down. Open the blinds.",
            "Sit up until both feet touch the floor.",
            "Walk to the sink. Splash your face.",
            "Grab the shirt you laid out. Put it on.",
            "Make the bed while you’re standing next to it.",
            "Leave the room before you open an app.",
        ],
        "personal": [
            "You turned a 44 into a 99 through practice. Get up and give yourself another morning to get better.",
            "Do one Calc III problem while your head is clear. Draw the region before you touch the bounds.",
            "Get up and write the linked-list method you keep putting off. Start by drawing the nodes.",
            "You’ve spent enough time opening five tabs to check one deadline. Get up and build the calendar you wish Purdue gave you.",
            "Summer in Minnesota starts with something you can do from West Lafayette this morning. Finish one application.",
            "Open MidtermLab and do the problem you’d least want to see on the real exam.",
            "You wanted four days in the gym this week. Put your shoes on and make one of them today.",
            "That Chrome extension is more convincing when somebody can install it. Get up and fix the part that makes you hesitate to share it.",
            "You know how good it feels when the last Ed test turns green. Put your feet down and go find out what that test is catching.",
            "Get out of bed and run your own project from a fresh checkout. Give yourself something you’d be excited to show in an interview.",
        ],
        "cinematic": [
            "Campus is still dark. The sidewalk is empty. Be the first set of footsteps.",
            "The room is cold. The floor is colder. Stand anyway.",
            "Open the blinds. Let the gray light in. The day’s already here.",
            "The alarm cuts through the room. This time, sit up before the second ring.",
            "The clock changes. The room stays quiet. Move first.",
            "There’s a desk lamp glowing in the building across from yours. Turn yours on.",
            "Get your shoes on while you can still hear the heat clicking through the pipes.",
            "The hallway is empty. Zip your jacket and step into it.",
            "The sun comes up either way. Give it a chance to catch you outside.",
            "If this were the scene where you finally followed through, the next shot would be your feet hitting the floor.",
        ],
        "calm_but_firm": [
            "You can wake up slowly with your feet on the floor.",
            "Leave the whole day alone for a minute. Sit up and take a drink of water.",
            "The morning can be quiet. Stand up, put on something warm, and keep it quiet.",
            "If the day feels heavy, start with the light switch.",
            "It’s okay to be tired. Walk to the sink and see how you feel there.",
            "Yesterday can stay where it is. Open the blinds and give yourself a fresh morning.",
            "Take one breath sitting up. Then take the next one standing.",
            "A rough start still counts. Get dressed at whatever speed you’ve got.",
            "You can figure out the schedule after you’ve made it to the kitchen.",
            "Give yourself a little daylight before you decide how the day is going.",
        ],
    }
    quote_preference = quote_preference.strip().lower()
    category_quotes = quotes.get(quote_preference, quotes["motivational"]) # The category is a free text field so if its typed wrong or left blank, it still gives the user a quote.
    available = [quote for quote in category_quotes if quote not in used_quotes]
    return random.choice(available) if available else None

    
def send_notification(settings, used_quotes=()):
    topic = settings["ntfy_topic"].strip()
    reason = settings["reason"]
    quote = pick_quote(settings["quote"], used_quotes)

    message = f"{reason}\n\n{quote}" if quote is not None else reason # Keep sending the wake up reason after all quotes have been used
    response = requests.post(
        f"https://ntfy.sh/{topic}",
        data=message.encode("utf-8"),
        timeout=10, # The scheduler holds the state lock during this request, so a short timeout prevents a long delay in the next reminder, for the I'M up button.
    )
    response.raise_for_status() # Let HTTP failures reach the scheduler before it uses a reminder or records the quote as used, so it can retry the reminder later.
    return quote


MAX_NAGS = 10
NAG_INTERVAL = 60 # 60 seconds
state_lock = threading.Lock() # The Scheduler and "I'm up" routes share this lock so a reminder update cannot overwrite a confirmation update, and vice versa.

def load_state():
    try:
        with open("state.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_state(state):
    with open("state.json", "w") as f:
        json.dump(state, f)
    

def run_scheduler():
    while True:
        try:
            with open("settings.json", "r") as f: # Reload settings on each check so a new wake time takes effect without restaring Flask.
                settings = json.load(f)

            with state_lock:
                state = load_state()
                now = datetime.now()
                today = now.date().isoformat()
                wake_time_text = settings.get("waketime")
                topic = (settings.get("ntfy_topic") or "").strip()

                if wake_time_text and topic:
                    wake_time = datetime.strptime(wake_time_text, "%H:%M").time()
                    sent_today = state.get("last_sent_date") == today
                    nag_count = state.get("nag_count", 1) if sent_today else 0 # Older state files only stored the send date, so a matching date counts as one reminder.
                    last_nag_at = state.get("last_nag_at", 0) if sent_today else 0

                    if ( # A check can happen just after the wake time, so an exact match could miss the reminder.
                        now.time() >= wake_time
                        and state.get("confirmed_date") != today
                        and nag_count < MAX_NAGS
                        and time.time() - last_nag_at >= NAG_INTERVAL # Use the last send time so checking every 30 seconds doesnt actually send a reminder every 30 seconds.
                    ):
                        used_quotes = state.get("used_quotes", []) if sent_today else [] # Keep today's quote history on the disk, in case of a restart, so it doesnt repeat a quote.
                        quote = send_notification(settings, used_quotes)

                        if quote is not None:
                            used_quotes.append(quote)

                        state["used_quotes"] = used_quotes
                        state["last_sent_date"] = today
                        state["nag_count"] = nag_count + 1
                        state["last_nag_at"] = time.time()
                        save_state(state)
        except FileNotFoundError:
            pass # On first starting, settings.json will not exist yet until the user saves their form.
        except (OSError, ValueError, requests.RequestException) as error:
            print(f"Scheduler: {error}") # A temporary file or network error should leave the scheduler available for the next check

        time.sleep(30)

@app.post("/im-up")
def im_up():
    with state_lock:
        state = load_state()
        state["confirmed_date"] = datetime.now().date().isoformat() # store the date so that the confirmation expires tomorrow without a separate reset step.
        save_state(state)

    return redirect(url_for("home"))



@app.route("/home", methods=['GET', 'POST'])
def home():

    if os.path.exists("settings.json"):
        with open("settings.json", "r") as f:
            settings = json.load(f)
    else:
        settings = {
            "waketime": "",
            "reason": "",
            "quote": "",
            "ntfy_topic": ""
        }
    if request.method == 'POST':
        waketime = request.form.get("waketime")
        reason = request.form.get("reason")
        quote = request.form.get("quote")
        ntfy_topic = request.form.get("ntfy_topic")
        
        settings = {
            "waketime": waketime,
            "reason": reason,
            "quote": quote,
            "ntfy_topic": ntfy_topic
        }

        with open("settings.json", "w") as f:
            json.dump(settings, f)

        return render_template("home.html", posts=posts, settings=settings)

    else:
        return render_template("home.html", posts=posts, settings=settings)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    threading.Thread(target=run_scheduler, daemon=True).start()
    app.run(debug=True, use_reloader=False) # Disable Flask's reloader because its second process would start another scheduler thread.
