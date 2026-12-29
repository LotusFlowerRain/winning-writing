#!/usr/bin/env python3
"""Check an English draft for the habits that lose busy readers.

Usage:
    python check_draft.py draft.txt --type cold-email
    some-command | python check_draft.py - --type all-hands

No installation needed (Python 3.8 or later, standard library only).
Every flag is a question, not an order. The script cannot judge whether the
message is right for the reader. It never changes the draft or sends it anywhere.
"""
import argparse
import datetime
import re
import statistics
import sys

# type: (too short below, target up to, hard ceiling)
LENGTH = {
    "cold-email": (40, 150, 300),
    "follow-up": (10, 80, 120),
    "work-email": (10, 120, 250),
    "all-hands": (50, 250, 400),
    "board": (50, 250, 350),
    "op-ed": (600, 900, 1200),
    "abstract": (100, 250, 300),
    "linkedin": (40, 300, 400),
    "thank-you": (40, 300, 350),
    "feedback": (50, 250, 400),
    "article": None,
    "paper": None,
}
EMAIL = {"cold-email", "follow-up", "work-email", "all-hands", "board", "thank-you"}
RESEARCH = {"abstract", "paper"}

OPENERS = [
    r"hope (?:this|that|you|all|everyone|everything)", r"trust (?:this|you)",
    r"my name is", r"i am writing to", r"i'?m writing to", r"i am reaching out",
    r"i'?m reaching out", r"i (?:just |only )?wanted to reach out", r"good (?:morning|afternoon|evening|day)",
    r"greetings", r"sorry to (?:bother|disturb)", r"i know (?:that )?you(?:'re| are) (?:very |extremely |so )?busy",
    r"you (?:probably |may |might )(?:do ?n[o']t|not) remember", r"as (?:we all|you) know",
    r"with the (?:rapid |fast )?development of", r"in today'?s", r"in recent years",
]
WEAK_ASKS = [
    r"pick your brain", r"(?:grab|get|have) (?:a )?(?:quick )?coffee", r"coffee chat",
    r"(?:love|appreciate) your advice", r"would love to connect", r"let'?s connect",
    r"at your earliest convenience", r"please kindly", r"kindly (?:find|review|reply|note|advise)",
    r"look(?:ing)? forward to (?:hear(?:ing)? from you|your (?:reply|response))", r"just (?:checking in|following up)",
    r"if you have any questions,? (?:please )?(?:feel free|do not hesitate|don'?t hesitate)",
    r"attached please find", r"please find (?:attached|enclosed|my)", r"any position",
    r"get(?:ting)? the word out", r"love to be featured",
]
JARGON = [
    r"leverag\w+", r"synerg\w+", r"impact(?:ful|ed|ing|s)?", r"disrupt(?:ive|ion|ing|ed)?",
    r"innovat\w+", r"monetiz\w+", r"productiz\w+", r"empower\w*", r"utiliz\w+", r"paradigm\w*",
    r"cutting[- ]edge", r"best[- ]in[- ]class", r"world[- ]class", r"game[- ]chang\w+",
    r"value[- ]add\w*", r"at the intersection of", r"ecosystem", r"holistic\w*",
    r"deep dive", r"move the needle", r"low[- ]hanging fruit", r"circle back", r"touch base",
    r"bandwidth", r"stakeholders?", r"streamlin\w+", r"right[- ]?siz\w+", r"headwinds",
    r"strategic priorit\w+", r"results[- ](?:driven|oriented)", r"passionate", r"thought leader\w*",
    r"going forward", r"mission[- ]critical", r"optimi[sz](?:e|ing) headcount",
]
JARGON_RESEARCH = [
    r"novel", r"groundbreaking", r"state[- ]of[- ]the[- ]art", r"attracted (?:more and more|much|considerable|increasing) attention",
    r"great significance", r"good performance", r"plays? an? (?:important|vital|crucial|key) role",
    r"further research is needed", r"paradigm\w*", r"leverag\w+", r"utiliz\w+",
]
HEAVY = {
    r"in order to": "to", r"due to the fact that": "because", r"a large number of": "many, or the number",
    r"(?:make|made|making) (?:an? )?improvements?": "improve", r"carr(?:y|ied|ying) out": "do, run, test",
    r"conduct(?:ed|ing)? (?:an? )?(?:analysis|investigation|study|experiments?)": "analyse, investigate, test",
    r"in the aspects? of": "on, for", r"at this point in time": "now", r"at the moment": "now, or delete",
    r"has the ability to": "can", r"is able to": "can", r"more and more": "more, or a number",
    r"discuss(?:ed|ing)? about": "discuss", r"according to my opinion": "delete",
    r"i very appreciate": "I appreciate", r"with regards? to": "on, about", r"prior to": "before",
    r"in the event that": "if", r"for the purpose of": "to, for",
}
HEDGES = [
    r"i think", r"i believe", r"i feel(?: like)?", r"in my opinion", r"kind of", r"sort of",
    r"maybe", r"perhaps", r"possibly", r"potentially", r"i was wondering if", r"i'?m not an expert",
    r"i'?m just an?", r"i am just an?",
]
MACHINE = [
    r"delv\w+", r"tapestry", r"testament to", r"underscor\w+", r"pivotal", r"seamless\w*",
    r"evolving landscape", r"ever[- ]changing", r"it(?:'s| is) worth noting", r"it(?:'s| is) important to note",
    r"(?:not|\w+n't) (?:just|only|merely|simply) (?:about )?[^.;:!?]{2,60}[,;.] ?(?:but|it'?s|it is|they'?re|this is)\b", r"furthermore", r"moreover",
    r"showcas\w+", r"intricate", r"vibrant", r"multifaceted", r"meticulous\w*", r"realm of",
    r"(?:serves?|stands?) as an?", r"boasts?", r"at its core",
    r"experts (?:agree|say|believe)", r"(?:studies|research) (?:show|shows|suggests?) that",
    r"in conclusion", r"fosters? (?:a|an)", r"navigat\w+ (?:the )?(?:complex\w*|challeng\w*|uncertain\w*)",
    r"emerge stronger", r"in these (?:challenging|difficult|uncertain) times",
]
# A comment hung on the end of a sentence: ", highlighting our commitment to quality".
TAIL = (r",\s+(?:highlighting|underscoring|reflecting|showcasing|demonstrating|emphasizing|emphasising|reinforcing|"
        r"signaling|signalling|symbolizing|solidifying|cementing|fostering|marking)\b[^.;!?\n]{0,40}")
ANNOUNCE = [
    r"the reason is simple", r"the (?:answer|truth|result|bottom line) is(?: simple| clear)?:", r"here'?s the (?:thing|deal|kicker|problem)",
    r"here'?s (?:what|why|how) [^.:!?\n]{2,40}:", r"let'?s (?:dive|jump) in", r"let that sink in", r"make no mistake", r"let me be clear",
    r"(?:want(?:ed)?|like) to (?:share|provide|give you) (?:a |an |some )?(?:quick |brief |important |exciting )?(?:update|news|overview)",
    r"(?:thrilled|excited|delighted|proud) to (?:announce|share|introduce|unveil)", r"what (?:really|truly) matters",
    r"that'?s (?:the|what) (?:real |makes )[^.!?\n]{2,40}",
]
EMAIL_FORMULA = [
    r"(?:came|come) across your", r"(?:deeply|truly|very|really|particularly) (?:impressed|inspired|resonat\w+)", r"resonat(?:e|es|ed) (?:deeply |strongly )?with",
    r"align(?:s|ed)? (?:perfectly|closely|well|strongly) with", r"(?:welcome|love|appreciate|cherish|value) the (?:opportunity|chance) to",
    r"would you be open to", r"no worries if", r"rest assured", r"working (?:diligently|tirelessly|around the clock)",
    r"time and consideration", r"(?:truly|sincerely|deeply|greatly) appreciate", r"thank you for your (?:continued )?(?:understanding|support|patience|dedication)",
]
RESIDUE = [
    r"(?:certainly|absolutely|sure|of course)! (?:here|i)", r"here(?:'s| is) (?:a|an|the|your) (?:polished|revised|rewritten|improved|refined|updated|more \w+) (?:version|draft|email)",
    r"great question", r"i hope this helps", r"as an ai", r"let me know if you(?:'d| would) like me to (?:adjust|change|make|refine|tweak|revise|shorten)",
    r"\[your name here\]",
]
LOADED = [
    r"smil\w+", r"cheerleader", r"dramatic\w*", r"emotional\w*", r"abrasive", r"bossy", r"feisty", r"shrill",
    r"aggressive\w*", r"difficult person", r"sensitive", r"nurturing", r"articulate", r"attitude",
]
FILLER_ADVERBS = {"very", "really", "quite", "just", "currently", "presently", "basically", "actually"}
NOT_ADVERBS = set((
    "family only early daily weekly monthly yearly quarterly hourly reply apply supply assembly friendly likely "
    "unlikely july italy ally rally rely fly ugly holy jelly belly bully anomaly butterfly multiply comply imply "
    "costly lovely lonely elderly timely orderly folly tally sly ply homily emily kelly sally billy molly lily "
    "deadly silly hilly chilly ghostly worldly scholarly leisurely melancholy monopoly panoply wily burly curly "
    "surly pebbly wobbly smelly woolly kindly doily dolly holly polly beverly kimberly "
).split())
IRREGULAR = (
    "made done given taken seen known shown found held built sent paid kept left lost told written driven chosen "
    "broken spoken grown drawn thrown worn torn born begun brought bought caught taught thought felt met read run "
    "set put cut hit led won understood"
).split()
NOT_PARTICIPLE = {"need", "speed", "feed", "seed", "indeed", "hundred", "red", "bed", "excited", "interested",
                  "tired", "worried", "pleased", "concerned", "married", "delighted", "thrilled", "limited",
                  "supposed", "used", "open", "seven", "ten", "eleven", "often", "even", "golden", "wooden"}

COMMON = set((
    "a about above after all also although am an and another any anyone anything are as ask at attached because before below "
    "best between both bring but by call can choose click close come could dear did do does due during each earlier either "
    "every everyone everything few finally find first five for four from get give go good great greetings had half has "
    "have he hello her here hey hi his how however i if in instead important into is it its job join just keep last later let like "
    "look make many may meet message more most much must my name near new next no nobody none not nothing now of off on "
    "once one only open operators or other our out over people pick please ps put quick re read regards reply right run save say "
    "second see send sensors set several she should show sign since sincerely so some someone something soon start still "
    "stop subject such take talk team tell ten thank thanks that the their them then there these they this those three "
    "through to today together tomorrow tonight too try two under until up update use very want was we welcome well were what "
    "when where whether which while who why will with without would write yes yesterday yet you your yours best warmly "
    "english i'm i've i'd i'll we're we've we'll you're you'll it's that's don't let's january february march april may "
    "june july august september october november december monday tuesday wednesday thursday friday saturday sunday"
).split())


def find_names(text):
    """Capitalised words that look like people, places or organisations. Errs on the side of listing too many."""
    names = []
    for m in re.finditer(r"[A-Z][\w'&-]*(?:[ ](?:(?:of|de|la|van|von|the|and)[ ])?[A-Z][\w'&-]*)*", text):
        parts = m.group(0).split()
        before = text[:m.start()].rstrip(" \"'(\u201c*")
        starts = not before or before[-1] in ".!?:;\n" or bool(re.search(r"\n\s*(?:[-*\u2022]|\d+[.)])$", before))
        while parts and parts[0].lower().strip("'") in COMMON:
            parts, starts = parts[1:], False
        while parts and parts[-1].lower() in COMMON:
            parts = parts[:-1]
        if parts and parts[0].lower() in {"of", "de", "la", "van", "von", "the", "and"}:
            parts = parts[1:]
        if not parts:
            continue
        name = " ".join(parts)
        if starts and len(parts) == 1 and re.search(r"(?:ing|ed|ly|tion|ment|[^s]s)$", name) and text.count(name) < 2:
            continue
        if len(name) > 1 and not any(name in x or x == name for x in names):
            names = [x for x in names if x not in name] + [name]
    return names


def find(patterns, text):
    out = []
    for p in patterns:
        for m in re.finditer(r"\b(?:" + p + r")(?!\w)", text, re.I):
            out.append((m.start(), " ".join(m.group(0).split())))
    seen, kept = set(), []
    for _, s in sorted(out):
        if s.lower() not in seen:
            seen.add(s.lower())
            kept.append(s)
    return kept


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_RE = r"(?P<day>Mon(?:day)?|Tue(?:s(?:day)?)?|Wed(?:nesday)?|Thu(?:r(?:s(?:day)?)?)?|Fri(?:day)?|Sat(?:urday)?|Sun(?:day)?)\b\.?"
MONTH_RE = (r"(?P<month>Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sept?(?:ember)?|"
            r"Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\b\.?")
NUM_RE, YEAR_RE = r"(?P<num>\d{1,2})(?:st|nd|rd|th)?\b", r"(?:,?\s+(?P<year>(?:19|20)\d{2})\b)?"
DATE_PATTERNS = [
    r"\b" + DAY_RE + r",?\s+(?:the\s+)?" + MONTH_RE + r"\s+" + NUM_RE + YEAR_RE,
    r"\b" + DAY_RE + r",?\s+(?:the\s+)?" + NUM_RE + r"\s+(?:of\s+)?" + MONTH_RE + YEAR_RE,
    r"\b" + MONTH_RE + r"\s+" + NUM_RE + YEAR_RE + r"\s+\(" + DAY_RE + r"\)?",
]


def wrong_weekdays(text, today=None):
    """Find dates such as 'Monday, January 12' whose weekday does not fit. Without a year, assume the last 90 days or the months ahead."""
    today = today or datetime.date.today()
    bad = []
    for pattern in DATE_PATTERNS:
        for m in re.finditer(pattern, text):
            month, num = MONTHS.index(m["month"][:3]) + 1, int(m["num"])
            years = [int(m["year"])] if m["year"] else [today.year - 1, today.year, today.year + 1]
            dates = []
            for y in years:
                try:
                    d = datetime.date(y, month, num)
                except ValueError:
                    continue
                if m["year"] or -90 <= (d - today).days < 276:
                    dates.append(d)
            if dates and DAYS[dates[0].weekday()][:3] != m["day"][:3]:
                bad.append(f'"{" ".join(m.group(0).split())}" ({m["month"]} {num}, {dates[0].year} is a {DAYS[dates[0].weekday()]})')
    return list(dict.fromkeys(bad))


def split_parts(raw):
    """Return (subject, body). Leading header lines are removed from the body."""
    subject, lines, in_head = None, [], True
    for line in raw.splitlines():
        if in_head:
            m = re.match(r"\s*\**\s*subject(?: line)?\s*\**\s*:\s*\**\s*(.+)", line, re.I)
            if m:
                subject = subject or m.group(1).strip(" *")
                continue
            if re.match(r"\s*(?:to|from|cc|bcc|date|other subjects?)\s*:", line, re.I):
                continue
            if line.strip():
                in_head = False
        lines.append(line)
    return subject, "\n".join(lines).strip()


GREETING = re.compile(
    r"^\s*(?:(?:dear|hi|hello|hey)\b[^\n,:]{0,40}?(?:[,:]|\s+[-\u2013\u2014]+|(?=\n))|(?:team|all|everyone|colleagues|board)\s*[,:]|"
    r"[A-Z][\w.' ]{0,30}[,:](?=\s*\n))\s*", re.I)


def sentences(text):
    t = re.sub(r"(?m)^\s*(?:[-*•]|\d+[.)])\s+", "", text)
    t = re.sub(r"\b(Mr|Mrs|Ms|Dr|Prof|St|vs|etc|Inc|Ltd|Co|Jr|Sr|No|Fig|Eq|approx)\.", r"\1", t)
    t = re.sub(r"\b(e)\.(g)\.|\b(i)\.(e)\.", lambda m: "".join(g for g in m.groups() if g), t)
    t = re.sub(r"\b([ap])\.m\.", r"\1m", t)
    t = re.sub(r"\b(P)\.\s?(S)\.", r"\1\2", t)
    parts = re.split(r"(?<=[.!?])[\"')\]”’]*\s+|\n\s*\n|\n", t)
    return [p.strip() for p in parts if len(re.findall(r"[A-Za-z']+", p)) >= 2]


def words(text):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,%$-]*", text)


def main():
    ap = argparse.ArgumentParser(description="Check an English draft for habits that lose busy readers.")
    ap.add_argument("file", help="text file to check, or - to read standard input")
    ap.add_argument("--type", default="cold-email", choices=sorted(LENGTH), help="kind of writing")
    ap.add_argument("--max", type=int, help="word limit set by the venue, for example 200")
    a = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    try:
        data = sys.stdin.buffer.read() if a.file == "-" else open(a.file, "rb").read()
    except OSError as e:
        sys.exit(f"Cannot read {a.file}: {e.strerror}")
    raw = data.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").replace("’", "'").replace("‘", "'")
    subject, body = split_parts(raw)
    if not body:
        sys.exit("The draft is empty.")

    kind, out = a.type, []
    research = kind in RESEARCH

    def add(level, title, items=None, note=""):
        shown = ""
        if items:
            shown = ": " + "; ".join(items[:8]) + (f" (+{len(items) - 8} more)" if len(items) > 8 else "")
        out.append((level, title + shown + (f". {note}" if note else "")))

    n = len(words(body))
    limits = LENGTH[kind]
    if a.max:
        limits = (min(limits[0], a.max // 2) if limits else 0, a.max, a.max)
    if limits:
        low, target, ceiling = limits
        if n > ceiling:
            add("FIX", f"{n} words. The limit is {ceiling}")
        elif n > target:
            add("LOOK", f"{n} words. Aim for {target} or fewer, unless each extra line earns its place")
        elif n < low:
            add("LOOK", f"{n} words. Is anything the reader needs missing?")
        else:
            add("OK", f"{n} words, within the target for {kind}")
    else:
        add("OK", f"{n} words. Check the limit of the venue")

    main_text = GREETING.sub("", body, count=1).strip()
    sents = sentences(main_text)
    first = sents[0] if sents else ""

    if kind in EMAIL:
        if subject:
            sw = len(subject.split())
            if re.fullmatch(r"(?:re: *)?(?:hello|hi|update|important update|quick question|introduction|following up|"
                            r"follow[- ]up|job (?:inquiry|opportunity.*)|opportunity|partnership.*|thank you|meeting)[.! ]*",
                            subject, re.I):
                add("FIX", f'Subject "{subject}" could go to anyone. Name the news, the gain or the link')
            if sw > 12:
                add("LOOK", f"Subject has {sw} words. Phones show only the first few")
            if "?" in subject and kind in {"cold-email", "follow-up"}:
                add("LOOK", "Subject has a question mark, which spam filters and strangers distrust")
            if "!" in subject or (subject.isupper() and sw > 1):
                add("FIX", "Subject has an exclamation mark or all capitals")
        else:
            add("LOOK", "No 'Subject:' line found")

    opening = " ".join(sents[:2])
    op = find(OPENERS, opening)
    if op:
        add("FIX", "The opening is spent on a stock phrase", op, "Start with the point")
    if kind in EMAIL:
        wa = find(WEAK_ASKS, body)
        if wa:
            add("FIX", "Stock phrase or weak ask", wa, "Say exactly what you want")

    left = re.findall(r"\[[^\]\n]{1,120}\]", raw) + re.findall(r"\b(?:TODO|TBD|XXX?)\b", raw)
    left = [x for x in left if not re.fullmatch(r"\[[\d,\s-]+\]", x)]
    if left:
        add("FILL", "Fill in before sending", left)
    wd = wrong_weekdays(raw)
    if wd:
        add("FIX", "The weekday does not fit the date", wd, "Find out which one is right")
    if re.search(r"[\u2013\u2014]|(?<=\S)[ \t]--?[ \t]", body):
        c = len(re.findall(r"[\u2013\u2014]|(?<=\S)[ \t]--?[ \t]", body))
        add("LOOK", f"{c} long dash(es). Many readers take them as a sign of machine text. Try a period or a comma")
    if body.count("!") > (0 if kind in {"cold-email", "board"} else 1):
        add("LOOK", f"{body.count('!')} exclamation mark(s)")

    jg = find(JARGON_RESEARCH if research else JARGON, body)
    if jg:
        add("LOOK", "Jargon or empty claim", jg, "Name the real thing, or give the evidence")
    hv = [f"{h} -> {r}" for p, r in HEAVY.items() for h in find([p], body)]
    if hv:
        add("LOOK", "Heavy phrase", hv)
    rs = find(RESIDUE, raw)
    if rs:
        add("FIX", "Left over from a chat with an AI", rs, "Delete")
    mt = find(MACHINE + ANNOUNCE + ([] if research else [r"robust"]) + (EMAIL_FORMULA if kind in EMAIL else []), body)
    mt += [" ".join(m.group(0).split()).strip(", ") for m in re.finditer(TAIL, body, re.I)]
    drama = re.search(r"(?:^|(?<=[.!?]))\s*No [\w' ]{2,30}\.\s+No [\w' ]{2,30}\.", body)
    if drama:
        mt.append(" ".join(drama.group(0).split()).strip("."))
    trios = re.findall(r"\b[a-z][\w-]+, [a-z][\w-]+,? (?:and|or) [a-z][\w-]+", body)
    if len(trios) > max(1, n // 150):
        mt.append(f"{len(trios)} lists of exactly three ({trios[0]}; {trios[1]})")
    starts = [re.sub(r"\W", "", s.split()[0]).lower() for s in sents]
    same = [w for w, x, y in zip(starts, starts[1:], starts[2:]) if w == x == y]
    if same:
        mt.append(f'three sentences in a row start with "{same[0].capitalize()}"')
    mt = [x for i, x in enumerate(mt) if not any(x.lower() in y.lower() for j, y in enumerate(mt) if j != i)]
    if len(mt) == 1:
        add("LOOK", "One sign of machine text", mt, "Fine if this writer would say it")
    elif mt:
        add("LOOK", f"{len(mt)} signs of machine text", mt, "Rewrite the passage, not only the words. See references/sound-human.md")
    if not research:
        hd = find(HEDGES, body)
        if hd:
            add("LOOK", "Hedge", hd, "Do you know it? Then say it plainly")

    if kind == "feedback":
        ld = find(LOADED, body)
        if ld:
            add("LOOK", "Loaded or personality word", ld, "Would you write it about anyone in this role? Describe the action instead")

    low_words = [w.strip(".,'") for w in re.findall(r"[a-z']+", body.lower())]
    adv = [w for w in low_words if (w.endswith("ly") and len(w) > 4 and w not in NOT_ADVERBS) or w in FILLER_ADVERBS]
    if len(adv) > max(2, n // 100):
        add("LOOK", f"{len(adv)} adverbs or fillers", sorted(set(adv)), "Delete each one and see if anything is lost")

    pv = []
    for m in re.finditer(r"\b(?:is|are|was|were|be|been|being)\s+(?:not\s+)?(?:\w+ly\s+)?(\w+)\b", body, re.I):
        w = m.group(1).lower()
        if (w.endswith("ed") and len(w) > 4 or w in IRREGULAR) and w not in NOT_PARTICIPLE:
            pv.append(" ".join(m.group(0).split()))
    if len(pv) > max(1, len(sents) // (4 if research else 8)):
        add("LOOK", f"{len(pv)} passive verbs", pv, "Say who did it, if it matters")

    if kind in {"cold-email", "follow-up"}:
        me = len(re.findall(r"\b(?:I|I'm|I've|I'd|my|me|we|our|us)\b", body))
        you = len(re.findall(r"\b(?:you|your|yours|you're|you've)\b", body, re.I))
        if me > 2 * max(you, 1):
            add("LOOK", f"'I/we' appears {me} times and 'you' {you} times. Is this about the reader?")

    lens = [len(words(s)) for s in sents]
    if lens:
        longest = max(range(len(lens)), key=lens.__getitem__)
        if lens[longest] > (40 if research else 30):
            add("LOOK", f'Longest sentence has {lens[longest]} words: "{sents[longest][:90]}..."')
        if len(lens) >= 6 and statistics.pstdev(lens) < 4:
            add("LOOK", f"Sentences are all about {round(statistics.mean(lens))} words long. Mix short and long")

    order = {"FIX": 0, "FILL": 1, "LOOK": 2, "OK": 3}
    print(f"Draft check: {kind}\n")
    for level, msg in sorted(out, key=lambda x: order[x[0]]):
        print(f"  {level:<4}  {msg}")

    print("\nFirst thing the reader sees:")
    if subject:
        print(f"  Subject: {subject}")
    print(f"  {first[:160]}")
    print("  Does this tell them what the email or text is about, and why it matters to them?")

    nums = list(dict.fromkeys(re.findall(
        r"[$€£¥]?\d[\d,.]*\d(?:\s?%|\s?[kKmMbB]\b)?|[$€£¥]?\d(?:\s?%)?", re.sub(r"(?m)^\s*\d+[.)]\s", "", body))))
    names = find_names(re.sub(r"\b(Mr|Mrs|Ms|Dr|Prof)\.\s+", r"\1 ", ((subject + "\n") if subject else "") + body))
    links = re.findall(r"https?://\S+|[\w.+-]+@[\w-]+\.[\w.]+", body)
    print("\nVerify against a source before sending:")
    print("  Numbers: " + (", ".join(nums[:25]) or "none"))
    print("  Names:   " + (", ".join(names[:25]) or "none"))
    if links:
        print("  Links:   " + ", ".join(links[:10]))
    gendered = sorted({g.lower() for g in re.findall(r"\b(?:he|him|his|she|her|hers|Mr|Mrs|Ms|Miss)\b", body, re.I)})
    if gendered:
        print("  Gender:  " + ", ".join(gendered) + ". Did someone tell you this, or is it a guess from the name?")
    print("\nIn your notes too: no guessed 'he' or 'she', and fewer words than the draft itself.")


if __name__ == "__main__":
    main()
