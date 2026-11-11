import os
import sys
sys.stdout.reconfigure(encoding='utf-8')
os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING'] = '1'
from pathlib import Path
import json
import av
from faster_whisper import WhisperModel

root = Path(__file__).parent
source = next(p for p in Path(r'C:\Users\ADMIN\Downloads').glob('*.m4a') if 'mp3cut.net' in p.name and p.stat().st_size == 6312034)
with av.open(str(source)) as container:
    print('Duration seconds:', container.duration / av.time_base, flush=True)
print('Loading small multilingual model on CPU int8', flush=True)
model_path = next(Path(r'C:\Users\ADMIN\.cache\huggingface\hub\models--Systran--faster-whisper-small\snapshots').iterdir())
model = WhisperModel(str(model_path), device='cpu', compute_type='int8', cpu_threads=6)
segments, info = model.transcribe(str(source), language='vi', beam_size=1, vad_filter=True, condition_on_previous_text=False, initial_prompt='Cuộc trao đổi học thuật. Thuật ngữ: mô hình ngôn ngữ lớn, LLM, knowledge graph, đồ thị tri thức, ontology, domain ontology, GraphRAG, RAG, baseline, benchmark, dataset, research assistant.')
rows=[]
with (root/'transcript_raw.txt').open('w', encoding='utf-8') as f:
    for s in segments:
        row={'start':s.start,'end':s.end,'text':s.text,'avg_logprob':s.avg_logprob}
        rows.append(row)
        line=f'[{s.start:07.2f} - {s.end:07.2f}] {s.text}'
        f.write(line+'\n'); f.flush()
        print(line, flush=True)
(root/'transcript_raw.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
print('DONE',flush=True)
