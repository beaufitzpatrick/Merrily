# New music (2027-01-01). Run LAST, after talk_apply.py, on both pages; safe to run twice, and a changed music.js replaces the old one.
# Needs audio/market-day.mp3, audio/lamp-in-the-window.mp3, audio/crossing-the-ribble.mp3, audio/the-snug.mp3 and audio/rain-on-the-roof.mp3 on the page.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]; s=open(p,encoding='utf-8',newline='').read()
js='/*<MUS>*/\n'+open(os.path.join(D,'music.js'),encoding='utf-8').read()+'/*</MUS>*/\n'
if '/*<MUS>*/' in s: s=re.sub(r'/\*<MUS>\*/.*?/\*</MUS>\*/\n',lambda m:js,s,count=1,flags=re.S)
else:
    m=re.search(r'^function gmToggle\(\).*\n',s,re.M); assert m,'FAIL gmToggle'
    s=s[:m.end()]+js+s[m.end():]
a="n:'Along the Cut',w:'On the canal'}"
for f,n,w in [('market-day','Market Day','Walking round the towns'),('lamp-in-the-window','Lamp in the Window','Moored up at night'),('crossing-the-ribble','Crossing the Ribble','The tidal crossing to Savick Brook'),('the-snug','The Snug','Inside the pubs'),('rain-on-the-roof','Rain on the Roof','Rain, snow and winter')]:
    row=",{f:'%s.mp3',n:'%s',w:'%s'}"%(f,n,w)
    if row not in s: assert s.count(a)==1,'FAIL soundtrack'; s=s.replace(a,a+row)
    a=row
open(p,'w',encoding='utf-8',newline='').write(s); print('music ok',len(s))
