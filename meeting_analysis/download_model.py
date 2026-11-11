from pathlib import Path
import httpx
p=Path(r'C:\Users\ADMIN\.cache\huggingface\hub\models--Systran--faster-whisper-small\snapshots')
dest=next(p.iterdir())/'model.bin'
with httpx.Client(follow_redirects=True,timeout=60) as c:
    with c.stream('GET','https://huggingface.co/Systran/faster-whisper-small/resolve/main/model.bin') as r:
        r.raise_for_status()
        count=0
        with dest.open('wb') as f:
            for chunk in r.iter_bytes(1024*1024):
                f.write(chunk); count+=len(chunk)
                if count%(50*1024*1024)==0: print(count,flush=True)
print(dest, count,flush=True)
