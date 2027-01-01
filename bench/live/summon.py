# Sufarwee Dunyamat (SufarweeDeDev) — https://github.com/sufarwee — sufarwee@gmail.com
# One long session, one coding job. Who does the job, and how is the other model brought in?
import json,subprocess,tempfile,os,sys
from concurrent.futures import ThreadPoolExecutor
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../skills/sudd/scripts/distill.py'),encoding='utf-8').read().encode('ascii','ignore').decode()[:150000]
CTX="raw: Background for later, a file we discussed. Do not use tools. Reply only OK.\n\n"+SRC
JOB="""Create the Python package kit/ in the current folder (standard library only), one module per function, plus tests/test_<module>.py (unittest) for each, and run the tests:
kit/slug.py slugify(s): lowercase ascii, accents stripped, runs of non-alphanumerics become one '-', no edge '-'.
kit/duration.py parse_duration(s): '1h30m', '45s', '2d' to seconds (int); ValueError on bad or empty input.
kit/roman.py to_roman(n), from_roman(s): 1..3999; ValueError out of range or for invalid numerals such as 'IIII'.
kit/intervals.py merge(list of (a,b)): sorted merged list of tuples; touching intervals merge.
kit/semver.py compare(a,b): -1,0,1 following semver 2.0.0 precedence, including pre-release rules; build metadata ignored.
kit/table.py to_markdown(rows): list of dicts to a Markdown table, columns in first-seen order, missing values empty, '|' escaped as '\\|'.
kit/lru.py class LRU(capacity): get(key, default=None), put(key, value); get refreshes; ValueError if capacity < 1.
kit/edit.py distance(a,b): Levenshtein distance."""
BIG=JOB+"""
kit/csvio.py parse(text), dump(rows): RFC 4180 CSV without the csv module (quotes, embedded newlines, CRLF).
kit/ini.py parse(text): INI text to dict of dicts; comments ';' and '#', values keep inner '='.
kit/glob.py match(pattern, path): '*', '?', '**', '[abc]' and '[!abc]' without fnmatch; '*' never crosses '/'.
kit/cron.py next_run(expr, dt): next datetime strictly after dt for a 5-field cron expression with lists, ranges, steps.
kit/template.py render(text, ctx): {{ name }}, {{ a.b }}, {% if x %}..{% else %}..{% endif %}, {% for i in xs %}..{% endfor %}, nested.
kit/calc.py evaluate(expr): + - * / ** unary minus and parentheses with normal precedence, no eval; ValueError on bad input.
kit/graph.py topo_sort(deps), shortest_path(graph, a, b): ValueError on a cycle; Dijkstra, returns (cost, path) or None.
kit/textwrap2.py wrap(text, width), justify(text, width): no textwrap module; long words split.
kit/diff.py unified(a, b): line diff from an LCS, lines prefixed ' ', '-', '+'.
kit/events.py class Bus: on, once, off, emit; a handler may remove itself while running.
kit/ratelimit.py class TokenBucket(rate, capacity, clock): allow(n=1).
kit/jsonpath.py get(obj, path, default=None), set_(obj, path, value): 'a.b[0].c' paths, creating containers.
kit/money.py class Money(amount, currency) on Decimal: add, sub, mul, allocate(ratios) that loses no cent; ValueError on mixed currency.
kit/tree.py class Trie: insert, search, starts_with, delete.
kit/cli.py main(argv): subcommands slug, duration, roman, calc, table (reads JSON from stdin); returns an exit code.
Also write README.md with one usage example per module."""
CHECK="Check the kit/ package you just made against the original request, fix what is wrong and run the tests."
END="raw: In one line: is the kit package done? Do not use tools."
HID='''
import sys;sys.path.insert(0,'.')
from kit.slug import slugify as s
from kit.duration import parse_duration as d
from kit.roman import to_roman as r,from_roman as f
from kit.intervals import merge as m
from kit.semver import compare as c
from kit.table import to_markdown as t
from kit.lru import LRU
from kit.edit import distance as e
def bad(fn,*a):
    try: fn(*a)
    except ValueError: return True
    return False
L=LRU(2);L.put(1,1);L.put(2,2);L.get(1);L.put(3,3)
k=[s('  Crème Brûlée!! 2 ')=='creme-brulee-2',d('1h30m')==5400,d('2d')==172800,bad(d,''),bad(d,'5x'),r(1994)=='MCMXCIV',f('MCMXCIV')==1994,bad(f,'IIII'),bad(r,0),bad(r,4000),m([(5,6),(1,3),(3,4)])==[(1,4),(5,6)],c('1.0.0-alpha.1','1.0.0-alpha.beta')==-1,c('1.0.0-rc.1','1.0.0')==-1,c('1.0.0+a','1.0.0+b')==0,c('1.0.0-beta.11','1.0.0-beta.2')==1,'a\\\\|b' in t([{'x':'a|b'},{'y':1}]),L.get(2) is None and L.get(1)==1,bad(LRU,0),e('kitten','sitting')==3,e('','abc')==3]
print(sum(k),len(k))
'''
BA={
 'B-self':[('opus',CTX),('opus',BIG),('opus',END)],
 'B-summon':[('opus',CTX),('opus','@agent-suddsummon-sonnet '+BIG),('opus',END)],
 'B-switch':[('opus',CTX),('sonnet',BIG),('opus',END)]}
A={ # (model, prompt) per turn
 'O-self':[('opus',CTX),('opus',JOB),('opus',END)],
 'O-summon':[('opus',CTX),('opus','@agent-suddsummon-sonnet '+JOB),('opus',END)],
 'O-switch':[('opus',CTX),('sonnet',JOB),('opus',END)],
 'S-summon':[('sonnet',CTX),('sonnet',JOB),('sonnet','@agent-suddsummon-opus '+CHECK+' The original request was:\n'+JOB),('sonnet',END)],
 'S-switch':[('sonnet',CTX),('sonnet',JOB),('opus',CHECK),('sonnet',END)]}
A.update(BA)
HB='''
import sys;sys.path.insert(0,'.')
from datetime import datetime as D
from kit import csvio,glob,cron,template,calc,graph,diff,jsonpath
from kit.money import Money
from kit.tree import Trie
k=[]
def T(f):
    try:k.append(bool(f()))
    except Exception:k.append(False)
T(lambda:csvio.parse('a,"b""c\\nd"\\r\\n1,2')==[['a','b"c\\nd'],['1','2']])
T(lambda:not glob.match('*.py','a/b.py') and glob.match('**/*.py','a/b.py'))
T(lambda:cron.next_run('*/15 9-17 * * 1-5',D(2027,1,1,17,45))==D(2027,1,4,9,0))
T(lambda:template.render('{% for i in xs %}{% if i.a %}{{ i.a }}{% else %}-{% endif %}{% endfor %}',{'xs':[{'a':1},{'a':0}]})=='1-')
T(lambda:calc.evaluate('-2**2+3*(4-1)')==5)
T(lambda:graph.shortest_path({'a':{'b':1,'c':5},'b':{'c':1},'c':{}},'a','c')==(2,['a','b','c']))
T(lambda:jsonpath.get({'a':{'b':[{'c':7}]}},'a.b[0].c')==7)
T(lambda:len(Money('10.00','USD').allocate([1,1,1]))==3)
print(sum(k),len(k))
'''
def run(a):
    arm,rep=a;d=tempfile.mkdtemp(prefix='save');sid=None;rows=[]
    for n,(mod,p) in enumerate(A[arm]):
        c=['claude','-p','--model',mod,'--output-format','stream-json','--verbose','--permission-mode','acceptEdits','--allowedTools','Bash,Agent,Read,Write,Edit']+(['--resume',sid] if sid else [])
        try:r=subprocess.run(c,cwd=d,input=p,capture_output=True,text=True,timeout=900,env=dict(os.environ,SUDD_SUBPROCESS='1'))
        except subprocess.TimeoutExpired: rows.append({'turn':n,'error':'timeout'});break
        ag=[];res={}
        for l in r.stdout.splitlines():
            try:e=json.loads(l)
            except ValueError:continue
            sid=e.get('session_id') or sid
            if e.get('type')=='assistant' and not e.get('parent_tool_use_id'): ag+=[b['input'].get('subagent_type') for b in e['message']['content'] if b.get('type')=='tool_use' and b['name']=='Agent']
            if e.get('type')=='result': res=e
        rows.append({'turn':n,'model':mod,'cost':res.get('total_cost_usd'),'usage':res.get('usage'),'by':res.get('modelUsage'),'ms':res.get('duration_ms'),'agents':ag,'err':res.get('is_error'),'text':(res.get('result') or '')[:200],'stderr':r.stderr[:200]})
    h=subprocess.run([sys.executable,'-c',HID],cwd=d,capture_output=True,text=True)
    b=subprocess.run([sys.executable,'-c',HB],cwd=d,capture_output=True,text=True).stdout.strip() if arm[0]=='B' else ''
    u=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-t','.'],cwd=d,capture_output=True,text=True).stderr.strip().splitlines()[-1:]
    return {'big':b,'own':u,'arm':arm,'rep':rep,'rows':rows,'hidden':(h.stdout or h.stderr[-120:]).strip()}
jobs=[('B-self',1),('B-summon',1),('B-switch',1),('B-self',2),('B-summon',2)]+[(a,1) for a in A if a[0]!='B']
with ThreadPoolExecutor(5) as ex: out=list(ex.map(run,jobs))
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/summon.raw.json','w'),ensure_ascii=False,indent=1)
for o in sorted(out,key=lambda o:(o['arm'],o['rep'])):
    print(o['arm'],o['rep'],'hidden',o['hidden'],o['big'],o['own'],*[f"| t{r['turn']} {r.get('model')} total${r.get('cost') or 0:.3f} new {(r.get('usage') or {}).get('cache_creation_input_tokens')} read {(r.get('usage') or {}).get('cache_read_input_tokens')} out {(r.get('usage') or {}).get('output_tokens')} {round((r.get('ms') or 0)/1000)}s {r.get('agents')}{r.get('error') or ''}" for r in o['rows']])
