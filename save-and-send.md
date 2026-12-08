# Save and send rules (both channels, from 2026-12-08)

Where this comes from: a Reel Eddie shared on 2026-12-08 (many.talks.biz, 7 Dec 2026, "why your posts die at 300 views").
Its claim: posts that travel get more **saves** than likes, because people save what they're scared to lose
(loss aversion, Kahneman & Tversky 1979). Its numbers are about X and one creator, so treat them as a direction.
They fit what Instagram says itself: **sends per reach** is its strongest signal for showing a Reel to new people
(see `creepy-studio/docs/research-2026-12.md`). The originality rules and the retention test still win where they differ.

## 1. Score by saves and sends, not likes
- Instagram: `tools/reel_stats.py` runs every Sunday 1:30 PM Sydney (workflow "Instagram scoreboard", or run it by hand)
  and writes `stats/instagram.md`: every Reel of both accounts ranked by **(saves + sends) per 1,000 views**, with follows per Reel.
- YouTube: use **shares per 1,000 views** (YTVV12) as the engagement score in the weekly review, not likes.
- A Reel with lots of likes but few saves or sends is not a winner. Copy what the top of the scoreboard did.

## 2. Give every Reel a reason to keep it or send it
- **Odd Archive = save.** The Instagram caption is the version worth keeping: the story in 2 short paragraphs,
  **one extra fact that is not in the video**, and the sources.
- **Creepy Studios = send.** Every story needs one "you have to see this" moment (the rewatch clue), and the caption
  asks for a send that fits this story, e.g. "Send this to the friend who still answers the door at night."
- One ask only, as the last line of the caption, before the AI line and hashtags. Rotate the wording.
  Never in the video itself (the loop stays seamless), never "like and follow". `tools/queue_reel.py` warns if the caption has no save/send line.

## 3. Talk to the viewer
- The Reel's tip "delete the word I" is for advice posts. Creepy stories stay first person in the video (that is the genre),
  but the caption turns to the viewer after the hook: "Would you have opened it?"
- Odd Archive captions and first comments say "you": "You've never heard of the deadliest pint in London."

## 4. Copy formats from small accounts, never their ideas
- Once a month, find small accounts in each niche where one Reel got **20x their follower count** in views.
  Write down the format (structure, length, on-screen devices, caption shape) in the research notes.
  Use the format with our own stories; the originality rules still apply.

## 5. The profile has to win the stranger in 3 seconds
- The creator in that Reel got 280K views on one post and kept 11 followers, because nobody could tell who made it.
- Each account's bio says what you get, how often, and why to trust it. Pin 3 Reels: the best by saves + sends,
  the newest "Your Call" Part 1 (Creepy) or best long episode cut (Odd Archive), and the newest Reel.
- Check follows per 1,000 views on the scoreboard every month. If it's low, fix the bio and pins first.

## 6. For long videos: show the map
- The Reel held people for 80 s with a visible plan: step tabs (1, 2, 3, 4 "?"), a progress bar with chapter flags,
  and a running number card. The last step stayed "?" until the end.
- Long episodes (Odd Archive, Creepy "Full Story") show a small chapter tracker with the last chapter hidden as "?"
  until it starts. Odd Archive names the idea behind the event on screen when there is one, with its source.
