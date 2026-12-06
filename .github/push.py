# Handy-Nachrichten, die ohne offene Webseite kommen müssen (läuft alle 5 Minuten als GitHub Action):
# abgelaufene Countdowns, Fortnite-Server wieder online und neue Endzeit der Fortnite-Wartung. Neue Ankündigungen schickt die Webseite selbst.
# Liest meta/news und meta/settings öffentlich aus Firestore, merkt sich Gesendetes in .push-state.json (Actions-Cache).
import calendar, datetime, json, os, re, sys, time, urllib.error, urllib.request
from zoneinfo import ZoneInfo

PROJ = 'alans-turnier-dc34c'
FS = f'https://firestore.googleapis.com/v1/projects/{PROJ}/databases/(default)/documents/'
EPIC = 'https://status.epicgames.com/api/v2/'
SITE = 'https://yuta7124.github.io/Alans-Turnier/'
KEY = 'AIzaSyAqFWeCgs-l-nfaPvwUFduOycepH8ux2dM'  # öffentlicher Web-Schlüssel aus config.js
STATE = '.push-state.json'
FIX = 'news-fix.json'          # vom täglichen Claude-Auftrag: automatisch verschobene Countdowns
SNAP = '.github/news.json'     # Countdowns für den Claude-Auftrag (der kommt nicht an Firestore)
TOPIC_RE = re.compile(r'^darkime-[a-z0-9-]{6,40}$')
H3 = 3 * 3600 * 1000


def get(url, hdr=None):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'darkime-push', **(hdr or {})}), timeout=20) as r:
        return json.load(r)


def val(v):
    if 'mapValue' in v: return {k: val(x) for k, x in v['mapValue'].get('fields', {}).items()}
    if 'arrayValue' in v: return [val(x) for x in v['arrayValue'].get('values', [])]
    if 'integerValue' in v: return int(v['integerValue'])
    if 'doubleValue' in v: return float(v['doubleValue'])
    for k in ('stringValue', 'booleanValue', 'timestampValue'):
        if k in v: return v[k]
    return None


def doc(path):
    # wie der Browser der Seite: mit Web-Schlüssel und Referer (falls der Schlüssel auf die Seite beschränkt ist)
    try: return {k: val(x) for k, x in get(FS + path + '?key=' + KEY, {'Referer': SITE, 'Origin': SITE.rstrip('/').rsplit('/', 1)[0]}).get('fields', {}).items()}
    except urllib.error.HTTPError as e: print('Firestore', path, e, e.read()[:500]); return None
    except Exception as e: print('Firestore', path, e); return None


def send(topics, title, msg, tags, prio=4):
    for t in topics:
        body = json.dumps({'topic': t, 'title': title, 'message': msg or ' ', 'tags': tags, 'priority': prio, 'click': SITE}).encode()
        try: urllib.request.urlopen(urllib.request.Request('https://ntfy.sh/', data=body, method='POST'), timeout=20)
        except Exception as e: print('ntfy', t, e)
    print('gesendet:', title, '->', len(topics))


def epic():
    """Fortnite-Status wie auf der Webseite: (st, done, until) mit st in online/part/maint/down, done = Ende der letzten
    abgeschlossenen Wartung, until = geplantes Ende der laufenden Wartung (ms, 0 = keins)."""
    j = get(EPIC + 'summary.json')
    try: sm = get(EPIC + 'scheduled-maintenances.json').get('scheduled_maintenances', [])
    except Exception: sm = []
    comps = j.get('components', [])
    grp = next((c for c in comps if c.get('group') and str(c.get('name', '')).strip().lower() == 'fortnite'), None)
    if not grp: return None, 0, 0
    kids = [c for c in comps if c.get('group_id') == grp['id']]
    ids = {c['id'] for c in [grp] + kids}
    isfn = lambda m: 'fortnite' in str(m.get('name', '')).lower() or any(c.get('id') in ids or 'fortnite' in str(c.get('name', '')).lower() for c in m.get('components') or [])
    mts = [m for m in j.get('scheduled_maintenances', []) if m.get('status') == 'in_progress' and isfn(m)]
    mt = bool(mts)
    inc = any(m.get('status') != 'resolved' and isfn(m) and m.get('impact') in ('major', 'critical') for m in j.get('incidents', []))
    core = [c for c in kids if any(k in str(c.get('name', '')).lower() for k in ('game services', 'login', 'matchmaking'))] or [grp] + kids
    allc = [grp] + kids
    if mt or any(c.get('status') == 'under_maintenance' for c in allc): st = 'maint'
    elif inc or any(c.get('status') == 'major_outage' for c in core): st = 'down'
    elif any(c.get('status') != 'operational' for c in allc): st = 'part'
    else: st = 'online'
    done = max([ms(m.get('resolved_at') or m.get('updated_at')) for m in sm if m.get('status') == 'completed' and isfn(m)] or [0])
    return st, done, max([ms(m.get('scheduled_until')) for m in mts] or [0])


def ms(t):
    try: return calendar.timegm(time.strptime(str(t)[:19], '%Y-%m-%dT%H:%M:%S')) * 1000
    except Exception: return 0


def hm_day(t): return datetime.datetime.fromtimestamp(t / 1000, ZoneInfo('Europe/Berlin')).strftime('%d.%m.%Y, %H:%M Uhr')


def hm(t): return datetime.datetime.fromtimestamp(t / 1000, ZoneInfo('Europe/Berlin')).strftime('%H:%M Uhr')


def main():
    now = int(time.time() * 1000)
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    news, sett = doc('meta/news'), doc('meta/settings')
    if news is None or sett is None: sys.exit(0)
    p = sett.get('push') or {}
    topics = [p.get('adm') or 'darkime-fn-76170da9bcf0'] + list((p.get('on') or {}).values())
    topics = list(dict.fromkeys(t for t in topics if isinstance(t, str) and TOPIC_RE.match(t)))
    items = news.get('items') or []
    fixes = {f['id']: f for f in (json.load(open(FIX)).get('fixes', []) if os.path.exists(FIX) else []) if isinstance(f, dict) and f.get('id')}
    snap = [{'id': it.get('id'), 'title': it.get('title'), 'text': it.get('text'), 'at': int(it.get('at') or 0)} for it in items if it.get('kind') == 'countdown']
    old = open(SNAP).read() if os.path.exists(SNAP) else ''
    new = json.dumps({'countdowns': snap}, ensure_ascii=False, indent=1) + '\n'
    if new != old: open(SNAP, 'w').write(new)
    for it in items:
        f = fixes.get(it.get('id'))
        if f and int(it.get('at') or 0) == f.get('oldAt'):
            it['at'] = f['at']
            k = f"fix:{it['id']}:{f['at']}"
            if k not in state and f['at'] > now:
                send(topics, f"📅 Verschoben: {it.get('title') or 'Countdown'}"[:120], (f"Neuer Termin: {hm_day(f['at'])}. " + str(f.get('why') or ''))[:400], ['date'])
            state.setdefault(k, now)
    ep = None
    for it in items:
        iid, title, text = str(it.get('id', '')), str(it.get('title') or 'Ankündigung'), str(it.get('text') or '')
        at = int(it.get('at') or 0)
        if it.get('kind') == 'countdown' and at:
            k = f'cd:{iid}:{at}'
            if at <= now < at + H3 and k not in state:
                send(topics, f'⏰ Jetzt ist es so weit: {title}'[:120], text[:300], ['alarm_clock'], 5)
            if at <= now: state.setdefault(k, now)
        if it.get('fn'):
            if ep is None:
                try: ep = epic()
                except Exception as e: print('Epic', e); ep = (None, 0, 0)
            st, done, until = ep
            if not st: continue
            fnm = it.get('fnm') or ''
            if fnm == 'on': eff = 'online'
            elif fnm != 'off' or st in ('maint', 'down') or done > int(it.get('fnSince') or 0): eff = st
            else: eff = 'off'
            up = eff in ('online', 'part')
            k = f'fn:{iid}'
            prev = state.get(k)
            # „Jetzt spielbar“ hat die Webseite schon gemeldet, darum nur automatische Wechsel
            if prev == 'down' and up and fnm != 'on':
                send(topics, '🟢 Fortnite ist online!', 'Die Server sind wieder da, du kannst spielen.' + (' (Epic meldet noch kleine Störungen)' if eff == 'part' else ''), ['green_circle', 'video_game'], 5)
            state[k] = 'up' if up else 'down'
            ku = f'fnu:{iid}'
            if not up and until and prev and state.get(ku) != until:
                send(topics, '⏰ Fortnite: neue Zeit', f'Voraussichtlich spielbar ab {hm(until)} (laut Epic).', ['alarm_clock', 'video_game'], 3)
            if until: state[ku] = until
    state = {k: v for k, v in state.items() if not (k[:3] in ('cd:', 'fix') and isinstance(v, int) and now - v > 30 * 86400000)}
    json.dump(state, open(STATE, 'w'))
    print('Status:', state)


if __name__ == '__main__':
    main()
