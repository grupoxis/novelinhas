import json,re,sys,unicodedata,difflib,os
from faster_whisper import WhisperModel
os.chdir(sys.argv.pop(1))
P={f"{p['n']:03d}":p for p in json.load(open('prompts.json',encoding='utf-8'))}
s=json.load(open('videos_state.json'))
m=WhisperModel('small',device='cpu',compute_type='int8')
norm=lambda t:re.sub(r'[^a-z0-9ñ ]','',''.join(c for c in unicodedata.normalize('NFKD',t.lower().replace('ñ','~')) if not unicodedata.combining(c)).replace('~','ñ')).split()
only=sys.argv[1:]
for k in sorted(s):
    if (only and k not in only) or not P[k]['text'] or 'file' not in s[k]['tries'][-1]: continue
    segs,_=m.transcribe(s[k]['tries'][-1]['file'],language='es')
    out=' '.join(x.text.strip() for x in segs)
    r=difflib.SequenceMatcher(None,norm(P[k]['text']),norm(out)).ratio()
    if r<0.9: print(k,round(r,2),'\n   roteiro:',P[k]['text'],'\n   ouvido: ',out,flush=True)
print('FIM')
