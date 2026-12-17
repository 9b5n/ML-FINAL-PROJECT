import random
import pandas as pd

# HEADING: 1. SET THEMES BY HUMAN
# A human defines 6 complaint themes and writes 14 simple templates for each theme.
def get_theme_templates():
    themes = {
        "Battery": [
            "My phone battery drains very fast even when I am not using it.",
            "The battery percentage drops from fifty to zero within ten minutes.",
            "The device does not charge properly and the battery stays at twenty percent.",
            "Battery life has become terrible after the last software update.",
            "The charger is connected all night but the battery never reaches full charge.",
            "My laptop battery dies suddenly without any low battery warning.",
            "The battery swells slightly and loses charge quickly during normal use.",
            "I have to carry a power bank everywhere because battery backup is poor.",
            "Charging takes more than four hours and the battery drains in one hour.",
            "The battery indicator shows wrong percentage and shuts down unexpectedly.",
            "Even on power saving mode the battery finishes before afternoon.",
            "Replacement battery also gives very weak backup on a single charge.",
            "The phone turns off at thirty percent battery while watching videos.",
            "Battery health dropped sharply and now it needs charging three times daily."
        ],
        "Screen": [
            "The display screen flickers continuously whenever I lower the brightness.",
            "There are dead pixels and green lines appearing on the screen.",
            "The touch screen stops responding in the bottom corner of the display.",
            "My screen went completely black even though the device is powered on.",
            "The glass display has a weird yellow tint and colors look washed out.",
            "Screen brightness is too dim to read anything outdoors in sunlight.",
            "The touch display registers phantom touches on its own.",
            "I noticed a bright white spot on the LCD screen right out of the box.",
            "The screen freezes for several seconds while scrolling through apps.",
            "Auto brightness on the screen keeps jumping up and down randomly.",
            "Display resolution looks blurry and text on the screen is not sharp.",
            "The screen cracked easily and the touch display is unresponsive.",
            "Half of the display screen is flickering with horizontal bars.",
            "Touch response on the screen is very slow when typing messages."
        ],
        "Delivery": [
            "My order delivery was delayed by five days without any prior update.",
            "The courier delivered the package to the wrong street address.",
            "The shipping box arrived crushed and torn during delivery transit.",
            "Tracking status has been stuck at dispatched for over a week now.",
            "Delivery agent did not call me and marked the parcel as customer unavailable.",
            "I received the wrong product color instead of what I ordered online.",
            "The package was left outside in the rain without a signature.",
            "Express delivery fee was paid but the parcel still arrived very late.",
            "Part of the accessories was missing from the delivered shipping box.",
            "Courier company rescheduled my delivery three times in a row.",
            "The parcel seal was broken when the delivery boy handed it over.",
            "Order was supposed to arrive yesterday but delivery is still pending.",
            "Delivery tracking link shows delivered but I never received the item.",
            "Packaging was poorly taped and the product box fell out during shipping."
        ],
        "Sound": [
            "The speaker produces a loud crackling noise whenever volume is above half.",
            "There is no audio coming from the left speaker during music playback.",
            "People cannot hear my voice clearly because the microphone sounds muffled.",
            "Sound volume is extremely low even at maximum volume settings.",
            "The headphone jack gives static buzz and distorted audio output.",
            "Bluetooth audio keeps disconnecting and sound stutters every few seconds.",
            "Speaker audio echoes badly during normal phone and video calls.",
            "No sound plays from the device speakers unless headphones are plugged in.",
            "The built in microphone picks up heavy background noise instead of voice.",
            "Sound quality is tinny with zero bass and harsh rattling noise.",
            "Audio and video are out of sync whenever I play movies on speakers.",
            "Ringer volume is too quiet so I miss important incoming calls.",
            "A sharp buzzing sound comes from the earpiece during every call.",
            "The microphone is dead so nobody can hear my voice on calls."
        ],
        "Heating": [
            "The device gets extremely hot after just ten minutes of browsing.",
            "My phone overheats while charging and becomes too hot to hold.",
            "Laptop cooling fan runs loudly and the keyboard area feels burning hot.",
            "High temperature warning pops up due to severe overheating.",
            "The back panel heats up badly during simple video calls.",
            "Overheating causes the system to slow down and lag heavily.",
            "Device temperature rises rapidly and feels hot even in my pocket.",
            "The charger adapter and phone both become dangerously hot while plugged in.",
            "Gaming for five minutes makes the processor overheat and feel very hot.",
            "Heat coming from the bottom vents is uncomfortable and hot on my lap.",
            "Phone camera closes because the device overheats in warm weather.",
            "Excessive heating started right after installing the latest firmware.",
            "The metal frame gets scorching hot when using mobile data.",
            "Thermal throttling happens constantly because the device overheats."
        ],
        "Service": [
            "Customer support kept me on hold for forty minutes without any help.",
            "The service center refused to honor my valid warranty claim.",
            "Support agent was rude and closed my complaint ticket without solving it.",
            "My device has been at the repair center for three weeks with no update.",
            "I emailed customer care four times and only received automated replies.",
            "The technician returned my product with the exact same problem unfixed.",
            "Warranty registration page is broken and support staff refuses to assist.",
            "Service center charged an unexpected fee even under warranty coverage.",
            "Nobody responds on the helpline number or live chat support.",
            "Complaint ticket was marked resolved even though nothing was repaired.",
            "Staff at the service desk had no knowledge about replacement policy.",
            "I asked for a refund weeks ago and customer service keeps delaying it.",
            "Repair center lost my original invoice and delayed the warranty service.",
            "Support team promised a callback within twenty four hours but never called."
        ]
    }
    return themes


# HEADING: 2. GENERATE 800 COMPLAINTS
# Randomly pick 800 complaints using fixed seed 42 and save to complaints.csv.
def generate_complaints(total_rows=800, seed=42):
    random.seed(seed)
    themes = get_theme_templates()
    theme_names = list(themes.keys())

    rows = []
    for _ in range(total_rows):
        theme = random.choice(theme_names)
        template = random.choice(themes[theme])
        rows.append({
            "complaint_text": template,
            "true_theme": theme
        })

    df = pd.DataFrame(rows)
    return df


def main():
    df = generate_complaints(total_rows=800, seed=42)
    # true_theme is saved only for checking later, NOT for training
    df.to_csv("complaints.csv", index=False)
    print(f"Generated {len(df)} complaints and saved to complaints.csv")
    print(df["true_theme"].value_counts())


if __name__ == "__main__":
    main()
