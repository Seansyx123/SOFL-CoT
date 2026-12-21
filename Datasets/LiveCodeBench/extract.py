"""Python 3. Run python3 extract.py in a new directory to rebuild, including private tests."""
import csv,json,hashlib,shutil,urllib.request,datetime
from pathlib import Path
rev='0fe84c3912ea0c4d4a78037083943e8f0c4dd505'
base='https://huggingface.co/datasets/livecodebench/code_generation_lite/resolve/'+rev+'/'
sizes=[1252609773,713377060,623360766,1204644685,557699297,134303240]
digests={'test.jsonl': '2bd02b38beb48e8c46b5b9987095d999ff38cd8efc255ea5d58974317c48f63f', 'test2.jsonl': '095df7c5daf15f882c51a9deb84085cff1e073495a5dbcf95015a564d485f3a3', 'test3.jsonl': '28ed26cc83363ce3f1fe2d5fad9f8393077beb1907b167a31bd3b32f80801b79', 'test4.jsonl': 'd711138ddaebfcf5f8ec6a4283ee677298c0f5c5d374a235af92aaf0584510da', 'test5.jsonl': '7f77571c2a6df0c2a72a3277650309f67e01e0008e18117e624633df53f81214', 'test6.jsonl': 'bb4c364f71921c4495a6ad15abe1a927350b720009f4933e2e71f8af0f6fd1f5'}
out=Path("LiveCodeBench" if "--compact" in __import__("sys").argv else "LiveCodeBench_full")
out.mkdir(exist_ok=True)
Path('raw').mkdir(exist_ok=True)
fields='platform question_id contest_id contest_date difficulty question_title'.split()
rows=[]
seen=set()
import sys
full='--compact' not in sys.argv
with (out/'index.csv').open('w',encoding='utf-8-sig',newline='') as idx:
 w=csv.writer(idx)
 w.writerow(fields+['source_file','line_number'])
 for year in ('2024','2025'):
  (out/(year+'.jsonl')).write_text('')
 for i,size in enumerate(sizes,1):
  file=Path('raw')/('test'+(str(i) if i>1 else '')+'.jsonl')
  if not file.exists() or file.stat().st_size!=size:
   print('Downloading',file,flush=True)
   with urllib.request.urlopen(base+file.name) as response,file.open('wb') as dest:
    shutil.copyfileobj(response,dest)
  assert file.stat().st_size==size
  h=hashlib.sha256()
  with file.open('rb') as src:
   for block in iter(lambda:src.read(1048576),b''):h.update(block)
  if h.hexdigest()!=digests[file.name]:raise ValueError('SHA-256 mismatch: '+str(file))
  with file.open('rb') as src:
   for n,line in enumerate(src,1):
    d=json.loads(line)
    dt=datetime.date.fromisoformat(d['contest_date'][:10])
    if dt.year<2024: continue
    assert dt.year in (2024,2025)
    key=d['platform'],d['question_id']
    if key in seen: print('Duplicate key',key)
    seen.add(key)
    w.writerow([d[f] for f in fields]+[file.name,n])
    rows.append(dt)
    if not full:
     d.pop('private_test_cases',None)
     line=json.dumps(d,ensure_ascii=False).encode()+b'\n'
    with (out/(str(dt.year)+'.jsonl')).open('ab') as h: h.write(line.rstrip(b'\n')+b'\n')
print(len(rows),min(rows),max(rows))
