"""tools/quota.py <monday YYYY-MM-DD> <used.json>
Plans which of next week's post slots to use so Metricool Free's 20 published posts per calendar month are used
in full but never exceeded. Every network a post goes to counts as one post. YouTube only.

used.json: {"YYYY-MM": <posts already published or scheduled in that month, counted per network>, ...}
           (build it from getScheduledPosts over each month: count len(providers) for every post that is
            PUBLISHED or PENDING/scheduled; ignore failed/error ones)

Weekly slots (Sydney 16:00): Mon Short, Tue Short, Wed LONG, Thu Short, Fri Short.
Rules: every Wednesday long video is reserved first; the rest of each month's 20 is shared out over the
remaining Short slots of that month; when only some Short slots fit, the best days win (Thu > Fri > Tue > Mon).
Prints JSON: [{"date": "...", "kind": "long"|"short"}...]"""
import sys, json, datetime as dt, calendar

BUDGET = 20
SHORT_DAYS = {0: "Mon", 1: "Tue", 3: "Thu", 4: "Fri"}
PRIORITY = [3, 4, 1, 0]   # Thu, Fri, Tue, Mon (Metricool best-time scores for this channel)


def month_key(d): return f"{d.year}-{d.month:02d}"


def month_dates(d):
    last = calendar.monthrange(d.year, d.month)[1]
    return [dt.date(d.year, d.month, k) for k in range(1, last + 1)]


def plan(monday, used):
    week = [monday + dt.timedelta(days=i) for i in range(5)]
    out = []
    for mk in sorted({month_key(d) for d in week}):
        days = [d for d in week if month_key(d) == mk]
        rest = [d for d in month_dates(days[0]) if d >= monday]          # this week onwards, same month
        longs_left = sum(1 for d in rest if d.weekday() == 2)
        short_slots_left = sum(1 for d in rest if d.weekday() in SHORT_DAYS)
        budget = BUDGET - used.get(mk, 0)
        take_long = any(d.weekday() == 2 for d in days) and budget >= 1
        short_budget = max(0, budget - longs_left)
        week_short_days = [d for d in days if d.weekday() in SHORT_DAYS]
        if short_slots_left:
            n = round(short_budget * len(week_short_days) / short_slots_left)
        else:
            n = 0
        n = max(0, min(n, len(week_short_days), short_budget))
        # leftover safety: never let this week's shorts eat a later Wednesday's reserved slot
        chosen = sorted(week_short_days, key=lambda d: PRIORITY.index(d.weekday()))[:n]
        if take_long: out.append({"date": [d for d in days if d.weekday() == 2][0].isoformat(), "kind": "long"})
        out += [{"date": d.isoformat(), "kind": "short"} for d in chosen]
    return sorted(out, key=lambda x: x["date"])


if __name__ == "__main__":
    monday = dt.date.fromisoformat(sys.argv[1])
    used = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
    print(json.dumps(plan(monday, used), indent=1))
