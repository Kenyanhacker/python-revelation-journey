# revelation_quest.py
# Text-based "Revelation Quest" game
# Author: ChatGPT (for Cj)
# Run with: python3 revelation_quest.py

import random
import time
import sys
from textwrap import dedent

def slowprint(text, delay=0.02):
    for ch in text:
        print(ch, end='', flush=True)
        time.sleep(delay)
    print()

def header(title):
    print("\n" + "="*len(title))
    print(title)
    print("="*len(title) + "\n")

class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.achievements = set()
        self.resources = {"faith": 3, "wisdom": 2}

    def gain(self, points):
        self.score += points
        slowprint(f"  [+{points} pts]  Total score: {self.score}", 0.01)

    def lose_faith(self):
        self.resources["faith"] -= 1
        slowprint("  [You feel shaken — faith -1]", 0.01)
        if self.resources["faith"] <= 0:
            slowprint("  ⚠️ Your faith is depleted. Pray and try again later.", 0.01)
    
    def add_achievement(self, name):
        if name not in self.achievements:
            self.achievements.add(name)
            slowprint(f"🏅 Achievement unlocked: {name}", 0.01)

def choose(prompt, options):
    slowprint(prompt)
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    while True:
        ans = input("> ").strip()
        if ans.isdigit() and 1 <= int(ans) <= len(options):
            return int(ans)
        # allow short text answers matching options
        for i,opt in enumerate(options,1):
            if ans.lower() == opt.lower() or ans.lower() == opt.split()[0].lower():
                return i
        slowprint("Choose one of the numbers shown above.")

def rapture_quiz(player):
    header("🌤️ The Rapture Quiz — Quick Test of Faith")
    q = ("In 1 Thessalonians 4:17, believers are said to be 'caught up' to meet the Lord. "
         "What is that event commonly called?")
    ans = choose(q, ["Rapture", "Tribulation", "Armageddon"])
    if ans == 1:
        slowprint("Correct — you held fast to hope!")
        player.gain(50)
        player.add_achievement("Taken Up")
    else:
        slowprint("Not quite. The faithful are 'caught up' — the Rapture.")
        player.lose_faith()

def tribulation_dodge(player):
    header("🌪️ Tribulation — The Dodge of Trials")
    slowprint("You face sudden trials: storms of choices and painful decisions. Dodge wisely!")
    rounds = 5
    safe = 0
    for r in range(rounds):
        side = random.choice(["left","right"])
        ans = input(f"Round {r+1}: dodge left or right? (l/r) > ").strip().lower()
        if ans and ans[0] == side[0]:
            slowprint("You dodged correctly!")
            safe += 1
            player.gain(10)
        else:
            slowprint(f"You were hit by a trial from the {side}.")
            player.lose_faith()
            time.sleep(0.4)
    if safe == rounds:
        player.add_achievement("Storm-Proof")
        player.gain(30)
    slowprint(f"Tribulation completed. Trials dodged: {safe}/{rounds}")

def beast_encounter(player):
    header("🐉 The Beast's Challenge — A Riddle for the Faithful")
    slowprint("The beast asks a riddle to test wisdom. Answer well to keep your standing.")
    riddles = [
        ("I am given to those who seek and ask; I guide choices and keep hearts steady. What am I?",
         ["Wisdom","Gold","Power"], 1),
        ("I can be small but I moves mountains; I is often counted in grains. What am I?",
         ["Faith","Wealth","Doubt"], 1),
        ("I cover wrongs and calm storms; I begin with 'for' and end with 'iveness'. What am I?",
         ["Forgiveness","Fame","Fire"], 1)
    ]
    q, opts, correct = random.choice(riddles)
    ans = choose(q, opts)
    if ans == correct:
        slowprint("The beast is silenced by truth — you answered rightly.")
        player.gain(40)
        player.add_achievement("Beast-Silencer")
    else:
        slowprint("You stumbled over the riddle. The beast demurs, but you press on.")
        player.lose_faith()

def armageddon_strategy(player):
    header("⚔️ Battle at Armageddon — Strategy Phase")
    slowprint("Armies gather. You must choose a strategy to stand firm with the faithful.")
    ans = choose("Pick a strategy:", ["Stand Fast (defense)", "Move Out (advance)", "Pray & Wait (support)"])
    if ans == 1:
        slowprint("You hold ground; many are inspired by your steadiness.")
        player.gain(30)
    elif ans == 2:
        slowprint("You charge wisely and disrupt the enemy's plan — risky but effective!")
        if random.random() < 0.7:
            player.gain(50)
            player.add_achievement("Bold Charge")
        else:
            slowprint("The move was costly; you survive but are shaken.")
            player.lose_faith()
    else:
        slowprint("Your prayers steady the hearts of many; leadership recognizes your service.")
        player.gain(35)
        player.add_achievement("Heart of Prayer")

def millennium_puzzle(player):
    header("🌿 Millennial Harmony — Build a Garden")
    slowprint("A simple puzzle: arrange values to balance 'Faith', 'Work', and 'Rest'.")
    target = 10
    slowprint("You have three choices to distribute 10 points among Faith, Work, and Rest.")
    while True:
        try:
            f = int(input("Points to Faith (0-10): "))
            w = int(input("Points to Work (0-10): "))
            r = int(input("Points to Rest (0-10): "))
        except ValueError:
            slowprint("Numbers only, fam. Try again.")
            continue
        if f<0 or w<0 or r<0 or f+w+r!=10:
            slowprint("They must be nonnegative and total exactly 10.")
            continue
        break
    # simple scoring: balanced wins
    balance = 10 - (abs(f-4) + abs(w-3) + abs(r-3))
    player.gain(balance*3)
    if balance >= 8:
        slowprint("Perfect harmony! The kingdom blooms under your watch.")
        player.add_achievement("Gardener of the Kingdom")
    else:
        slowprint("Good work — the land recovers slowly with your care.")

def final_judgment(player):
    header("⚖️ The Great White Throne — A Test of Heart")
    slowprint("Final short quiz: what matters most according to Scripture?")
    ans = choose("Which is the greatest according to 1 Corinthians 13?", ["Faith", "Love", "Wisdom"])
    if ans == 2:
        slowprint("Right: Love is greatest. Your heart is aligned.")
        player.gain(100)
        player.add_achievement("Heart of Love")
    else:
        slowprint("Scripture says love is the greatest; keep learning and growing.")
        player.lose_faith()

def new_heavens_ending(player):
    header("✨ New Heaven & New Earth — The Finale")
    slowprint(f"Congratulations, {player.name}! You reached the New Heavens.")
    slowprint("Rewards and final tally incoming...")
    time.sleep(0.8)
    slowprint(f"Final Score: {player.score}")
    if player.score >= 300:
        slowprint("Legendary ending unlocked: 'City Builder' — you shaped the Kingdom well!")
        player.add_achievement("City Builder")
    slowprint("\nAchievements earned:")
    for a in sorted(player.achievements):
        print(" -", a)
    slowprint("\nThanks for playing Revelation Quest — try different choices to see new outcomes!")

def prologue(player):
    header("🕊️ Revelation Quest — Prologue")
    slowprint(dedent(f"""
    Welcome, {player.name}. This is an adventurous, symbolic journey through
    the timeline of the Book of Revelation. You'll make choices, take tests,
    and collect achievements — all while learning the sequence of events!
    """), 0.01)
    time.sleep(0.4)

def play_game():
    header("REVELATION QUEST")
    name = input("Enter your name, brave traveler: ").strip() or "Traveler"
    player = Player(name)
    prologue(player)

    # Church Age: letters to churches mini-interaction
    header("🏛️ The Church Age — Letters to the Seven Churches")
    slowprint("You receive messages for seven churches. Choose one to open and respond.")
    letters = ["Ephesus (love lost)", "Smyrna (persecuted)", "Pergamum (compromise)",
               "Thyatira (corruption)", "Sardis (dead)", "Philadelphia (faithful)",
               "Laodicea (lukewarm)"]
    choice = choose("Which letter will you open?", letters)
    slowprint(f"You open the letter to {letters[choice-1]}. You respond with encouragement and truth.")
    player.gain(20)
    if choice == 6:
        player.add_achievement("Faithful Friend")

    # Rapture quiz
    rapture_quiz(player)

    # Tribulation phase
    header("⏳ Tribulation Begins")
    slowprint("Times become hard. You will face trials and tests.")
    tribulation_dodge(player)

    # Beast encounter (riddle)
    beast_encounter(player)

    # Mark of the Beast choice
    header("🔖 The Mark Decision")
    slowprint("A system asks everyone to accept a mark to trade — you must choose.")
    mark_choice = choose("Do you accept the mark to keep trading?", ["Refuse (stay faithful)", "Accept (compromise)"])
    if mark_choice == 1:
        slowprint("You refused; it costs you but keeps your conscience clear.")
        player.gain(40)
        player.add_achievement("Unmarked")
    else:
        slowprint("You accepted; you trade freely but feel the cost in your spirit.")
        player.lose_faith()

    # Armageddon strategy
    armageddon_strategy(player)

    # Bowls and cataclysm quick event
    header("🌩️ Bowls of Wrath — The Last Plagues")
    slowprint("Heaven pours out final judgments; the world convulses.")
    time.sleep(0.8)
    player.gain(25)

    # Millennial Kingdom
    millennium_puzzle(player)

    # Final rebellion (short luck check)
    header("🔥 Final Rebellion — One Last Test")
    slowprint("Satan returns for a final uprising. Will you stand with truth?")
    if random.random() < 0.75:
        slowprint("You stood strong. The rebellion fails.")
        player.gain(45)
        player.add_achievement("Last Stand")
    else:
        slowprint("It was a fierce night; you barely held the line and were humbled.")
        player.lose_faith()

    # Final Judgment & New Heavens
    final_judgment(player)
    new_heavens_ending(player)

def main_menu():
    header("Welcome to Revelation Quest!")
    slowprint("1) Play\n2) How to play\n3) Credits\n4) Quit", 0.01)
    while True:
        choice = input("> ").strip()
        if choice in ("1","play","p"):
            play_game()
            break
        elif choice in ("2","how","h"):
            slowprint(dedent("""
                How to play:
                - It's a choose-your-path text adventure with mini-games and quizzes.
                - Make choices by typing the number of the option or the single-letter shortcut.
                - Replay to explore different branches and unlock achievements.
                """))
        elif choice in ("3","credits","c"):
            slowprint("Made for Cj — 'Revelation Quest' (educational & entertaining).")
            slowprint("Uses symbolic, non-violent depictions; respects scripture imagery.")
        elif choice in ("4","quit","q"):
            slowprint("Goodbye — may your journey be blessed.")
            sys.exit(0)
        else:
            slowprint("Pick 1-4.")

if __name__ == '__main__':
    try:
        main_menu()
    except KeyboardInterrupt:
        slowprint("\nGame interrupted. Peace.")
