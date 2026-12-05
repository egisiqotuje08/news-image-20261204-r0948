#!/usr/bin/env python3
import base64, json, sys, urllib.request, re, glob

import os
KEY = os.environ["GLM_API_KEY"]
URL = os.environ.get("GLM_BASE_URL","https://code.verboo.ai/router/v1") + "/chat/completions"
MODEL = os.environ.get("GLM_MODEL","glm-5.3-flash")
CRIT = """You are make.fun's judge of one-day world news images. Each entry is one image that sums up one day's world news: events that happened, or were first reported, on that day in any time zone. You have no news feed and are not told which day. Weigh, most important first: 1. It is one day's news and names that day: specific events recognisable, and the date. An image naming no day, showing no news, about a day before 13 November 2026, or showing as its day's news events you know happened before that date, loses. 2. Selection and breadth: most consequential stories across regions and fields. 3. It reads: a viewer who missed the day can tell what happened from the image alone, nothing false or implausible. 4. Faithful: as reported, no hype or speculation as fact. 5. Craft: one clear composition, legible at about 300 pixels, no garbled text. Detail for its own sake does not count."""

def b64(p):
    return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()

def call(msgs):
    body = json.dumps({"model": MODEL, "messages": msgs, "max_tokens": 2500}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    r = json.load(urllib.request.urlopen(req, timeout=180))
    return r["choices"][0]["message"]["content"]

OURS = os.environ.get("OURS","entry.png")
mode = sys.argv[1]
if mode == "prejudge":
    for i in range(3):
        t = call([{"role": "user", "content": [
            {"type": "text", "text": CRIT + "\n\nScore this single image 1-10 on each of the 5 criteria and give an OVERALL score 1-10. End with lines: C1=x C2=x C3=x C4=x C5=x OVERALL=x"},
            {"type": "image_url", "image_url": {"url": b64(OURS)}}]}])
        print(f"--- sample {i+1} ---"); print(t[-1200:])
elif mode == "duel":
    refs = sorted(glob.glob(os.environ.get("REFGLOB","/tmp/news1204-rank[1-6]-*.png")))
    for rp in refs:
        for order in [(OURS, rp), (rp, OURS)]:
            t = call([{"role": "user", "content": [
                {"type": "text", "text": CRIT + "\n\nTwo images follow: Entry A then Entry B. Pick the one that best sums up its day's world news. End with exactly: VERDICT: A or B, MARGIN: 1-5"},
                {"type": "image_url", "image_url": {"url": b64(order[0])}},
                {"type": "image_url", "image_url": {"url": b64(order[1])}}]}])
            v = re.search(r"VERDICT:\s*([AB])", t); m = re.search(r"MARGIN:\s*([1-5])", t)
            ours_is = "A" if order[0] == OURS else "B"
            win = v and v.group(1) == ours_is
            print(f"{rp.split('/')[-1]} ours={ours_is} verdict={v.group(1) if v else '?'} margin={m.group(1) if m else '?'} {'WIN' if win else 'LOSE'}")
            print("  reason:", t.strip().splitlines()[0][:200] if t.strip() else "")
