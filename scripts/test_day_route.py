#!/usr/bin/env python3
"""Headless smoke test for /tools/day-route/.

Runs the page's inline script in dukpy with a tiny DOM stub, so a syntax error or
a broken render is caught before the page is pushed. Prints the rendered summary,
the timeline and any JS exception, for the URL given on the command line.

  python3 scripts/test_day_route.py "?spots=namdaemun,myeongdong,namsan&stay=myeongdong&rain=1"
"""
import json, re, sys, os
import dukpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, 'tools/day-route/index.html')
DATA = os.path.join(ROOT, 'tools/day-route/route-data.js')

STUB = r"""
var __store = {};
function El(tag){
  this.tag = tag || 'div'; this.innerHTML = ''; this.textContent = ''; this.hidden = false;
  this.children = []; this.attrs = {}; this.value = ''; this.type = ''; this.parentNode = null;
  this.classList = { add: function(){}, remove: function(){}, toggle: function(){}, contains: function(){ return false; } };
}
El.prototype.setAttribute = function(k, v){ this.attrs[k] = String(v); };
El.prototype.getAttribute = function(k){ return this.attrs[k] == null ? null : this.attrs[k]; };
El.prototype.addEventListener = function(){};
El.prototype.appendChild = function(c){ this.children.push(c); return c; };
El.prototype.querySelector = function(){ return new El(); };
El.prototype.querySelectorAll = function(){ return []; };
El.prototype.closest = function(){ return null; };
El.prototype.select = function(){};
function __q(sel){ if (!__store[sel]) __store[sel] = new El(); return __store[sel]; }
var document = {
  querySelector: __q,
  querySelectorAll: function(sel){ return []; },
  createElement: function(t){ return new El(t); },
  documentElement: {}, body: new El('body'), title: '',
  addEventListener: function(){}
};
var window = { };
var navigator = { language: 'en' };
var history = { replaceState: function(){}, pushState: function(){} };
var location = { search: SEARCH, pathname: '/tools/day-route/', origin: 'https://koreatravelbible.com', hash: '' };
function fetch(){ return { then: function(){ return this; }, catch: function(){ return this; } }; }
function setTimeout(){ return 0; }
function clearTimeout(){}
"""

TAIL = r"""
var __out = { tl: __q('#tl').innerHTML, sum: __q('#sumLine').textContent, sub: __q('#sumSub').textContent,
              title: document.title, count: __q('#cnt').textContent, empty: __q('#empty').textContent,
              prep: __q('#prepList').innerHTML };
JSON.stringify(__out);
"""


def page_script():
    html = open(PAGE, encoding='utf-8').read()
    blocks = re.findall(r'<script>([\s\S]*?)</script>', html)
    cand = [b for b in blocks if '"use strict"' in b]
    assert cand, 'inline app script not found'
    return cand[0]


def run(search):
    js = ('var SEARCH = ' + json.dumps(search) + ';\n' + STUB +
          open(DATA, encoding='utf-8').read() +
          '\ntry{\n' + page_script() + '\n}catch(e){ JSON.stringify({error: String(e && e.stack || e)}) }\n' +
          TAIL)
    try:
        return json.loads(dukpy.evaljs(js))
    except Exception as e:
        return {'error': 'dukpy: ' + str(e)}


def main():
    search = sys.argv[1] if len(sys.argv) > 1 else '?spots=namdaemun,myeongdong,namsan&stay=myeongdong'
    r = run(search)
    if 'error' in r:
        print('FAIL', r['error'][:2000]); return 1
    print('search  ', search)
    print('title   ', r['title'])
    print('count   ', r['count'])
    print('summary ', r['sum'], '|', r['sub'])
    print('empty   ', r['empty'])
    tl = r['tl']
    print('timeline', len(tl), 'chars')
    for m in re.finditer(r'<b>([^<]*)</b><small>([^<]*)</small>', tl):
        print('   •', m.group(1), '—', m.group(2))
    for m in re.finditer(r'<b>([^<]*)</b>', tl):
        pass
    rides = re.findall(r'<span class="tx"><b>([^<]*)</b>', tl)
    for x in rides:
        print('   ride:', x)
    print('prep   ', len(r['prep']), 'chars')
    return 0


if __name__ == '__main__':
    sys.exit(main())
