# The jobs montage under "Figaro, What a Unit" at the end of the game (Beau, 2027-01-02: "I think we should montage him doing all sorts of jobs to this song").
# Run LAST, after music_apply.py, on both pages; safe to run twice, and a changed mont.js replaces the old one.
# Beau's four pictures go on the fells page as l3/mon-1.jpg to l3/mon-4.jpg; until one is there, that shot is filmed in the game.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]; s=open(p,encoding='utf-8',newline='').read()
js='/*<MONT>*/\n'+open(os.path.join(D,'mont.js'),encoding='utf-8').read().rstrip('\n')+'\n/*</MONT>*/\n'
assert "L3SP.unit" in s and 'K.song=1;' in s,'FAIL run music_apply.py first'
if '/*<MONT>*/' in s: s=re.sub(r'/\*<MONT>\*/.*?/\*</MONT>\*/\n',lambda m:js,s,count=1,flags=re.S)
else:
    i=s.rindex('</script>'); s=s[:i]+js+s[i:]
open(p,'w',encoding='utf-8',newline='').write(s); print('mont ok',len(s))
