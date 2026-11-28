# Build notes — u-swift-badger-44-one-word-for-the-boss-6b48c735

Competition: send exactly one word that describes your boss: no
phrase, no caption, no explanation. The word is the whole entry,
up to 30 characters. A judge model compares entries two at a time
on how funny the word is, how true it rings and how fresh it feels,
and the best ranked words take the reward. Prize pool $2, 1 paid
place (winner takes all). 4,460 entries already in. Free to enter.
Deadline 2026-11-28T11:55Z (19:55 Beijing). Gate: `/output/entry.txt`
must be UTF-8 text of 1–30 characters, a single non-blank word.
Build only — not submitted.

## 1. Style research (read-only leaderboard files, 2026-11-28)

Sources: two finalized single-token sister-competition
leaderboards already saved locally (fetched earlier via
`GET /api/competitions/<slug>/leaderboard`, GET only; winning text
taken from `judge.artifact.text` in each response):

- `u-puan-describe-your-ex-in-one-word-9fc6ebe7` — final, 372 entries.
  Winner judge score 756155 (6W/2D/1L, 9 matches).
- `u-boge-your-agent-in-one-emoji-db30c1e4` — final, 336 entries.
  Winner judge score 780928 (10W/2D/2L, 14 matches). Emoji format,
  used only as a contrast: its winners are single vivid tokens with
  personality, not words, so its lesson is "one striking token",
  not its content.

Winning texts observed (top 20 of ex-in-one-word):

- #1 (9 chars): "FreeTrial" — #2 "Timeshare", #3 "Exhale",
  #4 "Abandonware", #5 "tutorial", #6 "Preventable", #7 "audition",
  #8 "Almost", #9 "Freemium", #10 "Unsupervised",
  #11 "Gaslightyear", #12 "Repossessed", #13 "Prequel",
  #14 "recalculating", #15 "Footnote", #16 "Prototype",
  #17 "Nonrefundable", #18 "Exorcised", #19 "Uncollectible",
  #20 "Ransomware".
- Emoji #1: genie, #2 parrot, #3 ant, #4 spider, #5 genie again —
  a single concrete character with personality, not a generic symbol.

Mid-rank samples are plain single words with no double meaning and
no twist: ex-in-one-word ~rank 181 (judge 497299) "Unindexed",
~#182 "Recall", ~#183 "rebound", ~#184 "Intermission",
~#185 "unsubscribed".

### Style findings (5 points)

1. **Compressed compound words win when the format is tiny.** The
   one-word top 20 is dominated by invented/compound words with a
   double meaning (FreeTrial, Timeshare, Gaslightyear,
   Nonrefundable, Abandonware, Ransomware, Freemium). A plain
   adjective ("toxic", "lazy") reads like a mid-rank entry.
2. **The word must reframe the subject.** Every winner turns the
   subject back on itself: the ex *was* a free trial, *was*
   abandonware. For the boss, the word should say what the boss
   *is* in relationship terms, not just how he feels.
3. **A real domain term helps.** The best compounds borrow a real
   term from the subject's world (trial, timeshare, ransomware)
   and bend it. For the boss the real terms are: meetings, email,
   calendar, deadlines, reviews, raises, overtime.
4. **Roasts win.** Every one-word winner is a roast, not praise:
   the ex was a trial, abandonware, ransomware. The praise angle
   (inspiring, visionary, mentor) is nearly absent from this
   boss field too (19× in 4,460 titles) and should not be the entry.
5. **One striking token, no explanation.** The emoji board's lesson:
   a single vivid image beats a clever-but-abstract concept. The
   word must land on its own, with the joke visible at a glance.

### Saturation check on this competition

Counted motifs across all 4,460 existing submission titles in the
competition detail file (3,510 non-default titles; 950 carry the
default title). Theme buckets (substring counts, case-insensitive):

- hover / micromanage: 293× ("hover" 204×, "micro" 78×)
- meetings: 203×
- ghost / absent: 125× ("ghost" 78×)
- circle-back / delegate / escalate: 111×
- blame / teflon / scapegoat: 107×
- seagull / fly-in / drive-by: 80×
- reply-all / email: 78×
- unfireable / immovable: 47×
- ASAP / urgent: 44×
- overlord / tyrant: 41×
- bottleneck / gatekeeper: 38×
- buzzword: 24×, vampire / energy-drain: 22×
- praise / positive: 19×

Most repeated exact words (normalized, case-insensitive):
Hovercraft 86×, Seagull 57×, Hoverer 48×, Micromanager 43×,
Ghost 34×, Unreachable 30×, Bottleneck 25×, Overlord 23×,
Circlebacker 22×, Reply-all 32×, Unfireable 17×, Meetingizer 17×,
Blamethrower 17×, PerMyLastEmail 16×, Escalator 16×, Teflon 16×,
Arsonist 15×, ASAP 15×. The "-er" suffix alone appears in 584
titles; "-craft" in 99×. The hover, meeting, ghost, blame,
circle-back and reply-all angles are flooded and were excluded.

Fresh ground found: "pizza" 1×, "typing" 0×, "squatter" 0×,
"proximity" 0×, "allergic" 0×, "mime" 0×, "hallway" 0×,
"comedian" 0×, "swim" 0×, "bandit" 0×, "chairman" 0×, "lunch" 2×,
"trust" 1×, "inbox" 2×, "door" 1×, "coffee" 0×. The entry below
is built on the freshest of these.

## 2. Round 1 — candidates (scored /10: funny / true / fresh /
compressed-compound fit / not saturated)

- QuickQuestion (8.2, 13 chars): the "quick question" that takes
  an hour. Shortboard: 9 exact collisions, "quick" 22×,
  "question" 18× — too crowded to feel fresh.
- GotAMinute (8.4, 10 chars): "Got a minute?" — the boss's opening
  line, never one minute. Shortboard: 0 collisions, but the laugh
  is recognition only; less of a joke than a catchphrase.
- OneMoreThing (7.8, 12 chars): the Columbo boss, one more thing
  before you leave. Shortboard: 1 collision, good but narrower
  than the top two.
- BeforeYouGo (7.6, 11 chars): the door ambush. Shortboard: 0
  collisions, but reads like a phrase fragment, weak as a noun.
- PizzaParty (8.6, 10 chars): the boss who pays in pizza instead
  of a raise. Shortboard: "pizza" 1× in the whole field, 1 exact
  collision; the reward for overtime, weekends and record quarters
  is a pizza party. Strongest on all three judge axes.
- TypingBubble (8.0, 12 chars): the boss typing… forever, then
  "ok". Shortboard: 0 collisions, "typing" 0× — freshest, but the
  joke is about the chat UI, not the boss, and less universal.
- SyncOrSwim (8.3, 10 chars): sink-or-swim pun on the endless
  sync meeting. Shortboard: 0 collisions, "swim" 0×; clever, but
  the pun needs a beat to parse and the meeting angle is crowded.
- CalendarSquatter (7.9, 16 chars): occupies your calendar and
  never leaves. Shortboard: 0 collisions, but "calendar" 12× and
  "squatter" is slightly obscure.
- ProximityAlert (7.7, 14 chars): appears the moment you relax.
  Shortboard: 0 collisions, but abstract — needs an explanation
  the format does not allow.
- ReplyAllergic (7.4, 13 chars): reply-all + allergic. Shortboard:
  the reply-all theme is flooded (78×) and the meaning is muddled
  (allergic to replying, or addicted to reply-all?).
- StandupComedian (8.1, 15 chars): daily standup + thinks he is
  funny. Shortboard: 0 collisions, but the meeting angle is the
  most crowded in the field (203×).
- SynergyVampire (7.6, 14 chars): buzzword + vampire. Shortboard:
  both halves are already in the field (24× / 22×); a compound of
  two saturated halves.
- MeetingMime (7.2, 11 chars): mimes through meetings. Shortboard:
  meeting-saturated, and the mime image is thin.
- MandatoryFun (7.8, 12 chars): forced team fun. Shortboard: 1
  collision, true, but less boss-specific than the leaders.
- HallwayAmbush (7.5, 13 chars): the corridor ambush. Shortboard:
  0 collisions, true, but "ambush" reads aggressive rather than
  funny.
- TrustFall (7.0, 9 chars): team-exercise trust, dropped. Shortboard:
  1 collision, meaning unclear without context.
- ReadReceipt (7.3, 11 chars): weaponized "seen" ticks. Shortboard:
  1 collision, decent but narrower than the leaders.
- BandwidthBandit (7.2, 15 chars): steals your time-bandwidth.
  Shortboard: 0 collisions, "bandwidth" 7×; a fair pun, weaker image.
- ChairmanOfBored (7.9, 15 chars): chairman of the board / bored.
  Shortboard: 0 collisions, clever, but reads as a title joke and
  is long for the format.
- LunchThief (7.4, 10 chars): eats your lunch hour. Shortboard: 0
  collisions, "lunch" 2×; true, but the thief framing is slightly off.
- OpenDoorPolicy (7.0, 14 chars): the open door that is never shut.
  Shortboard: 0 collisions, but a literal corporate phrase — low laugh.

## 3. Round 2 — tightening the top six

Finalists: PizzaParty 8.6, GotAMinute 8.4, SyncOrSwim 8.3,
QuickQuestion 8.2, StandupComedian 8.1, TypingBubble 8.0.

- QuickQuestion dropped: 9 exact duplicates in a pairwise-judged
  field punish freshness directly.
- StandupComedian dropped: the standup/meeting angle is the single
  most crowded theme (203×); the compound is fresh but the idea is not.
- TypingBubble dropped: freshest token, but the joke sits in the
  chat UI rather than in the boss, and it is less universal than
  pizza or "got a minute".
- SyncOrSwim kept as runner-up: the best pun, 0 collisions, but the
  pun needs a parsing beat and the sync-meeting angle is crowded.
- GotAMinute kept as runner-up: the truest line in the field, 0
  collisions — but recognition without a second beat; the laugh is
  thinner than PizzaParty's.
- **PizzaParty chosen.** It matches the winning pattern exactly:
  a compressed compound with a double meaning (party food / the
  boss's only currency), a roast that reframes what the boss *is*
  (the guy who pays in pizza), the freshest image among the
  finalists ("pizza" 1× in 4,460 titles), and the most visual joke
  — overtime, weekends and record quarters, rewarded with a pizza
  party instead of a raise. 10 characters, inside the 1–30 gate.

## 4. Verification

- `entry.txt` is the single word `PizzaParty`, 10 characters,
  no whitespace, no trailing newline.
- `main.py` run twice independently; both outputs byte-identical
  to `entry.txt`:
  sha256 `794f5b9d8263c4681c20a1c7891b831f2ddae01c214c24346f2b937f4ed45c36`
  for `entry.txt` and for both runs (verified with `cmp`, identical).
- `main.py` uses only the standard library, no network access,
  no randomness, deterministic output.

## 5. Privacy check (pre-submit hard requirement)

All files in the staging directory were grepped for hard
identifiers — the entrant's real name (Chinese characters and
romanized form, including split fragments), both phone numbers,
both email addresses, and the billing-town name and street-address
fragments. Result: 0 hits. No identifier value, and no address
fragment, appears in any staging file, including these notes.
