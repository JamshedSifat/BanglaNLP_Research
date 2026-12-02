from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
EXPECTED={'sentiment': ['Neutral','Positive','Negative'], 'emotion':['Love','Joy','Surprise','Anger','Sadness','Fear']}

def load_model(kind):
    import torch
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    path=ROOT/'models'/kind
    if not (path/'model.safetensors').is_file():
        raise FileNotFoundError(f'Missing {path}/model.safetensors. Run python setup_models.py first.')
    tokenizer=AutoTokenizer.from_pretrained(path,local_files_only=True)
    model, loading=AutoModelForSequenceClassification.from_pretrained(path,local_files_only=True,use_safetensors=True,output_loading_info=True)
    if loading.get('missing_keys') or loading.get('mismatched_keys') or loading.get('error_msgs'):
        raise ValueError(f'Checkpoint not loaded completely: {loading}')
    labels=[model.config.id2label[i] for i in range(model.config.num_labels)]
    if labels!=EXPECTED[kind]: raise ValueError(f'Unexpected {kind} labels: {labels}')
    device=torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model.to(device).eval()
    return tokenizer,model,device

def predict(bundle,kind,text,normalize=True,max_length=128):
    import torch
    tokenizer,model,device=bundle
    if normalize:
        from normalizer import normalize as bn_normalize
        text=bn_normalize(text)
    inputs=tokenizer(text,return_tensors='pt',truncation=True,max_length=max_length)
    inputs={k:v.to(device) for k,v in inputs.items()}
    with torch.inference_mode():
        logits=model(**inputs).logits[0]
        probs=(logits.softmax(dim=-1) if kind=='sentiment' else logits.sigmoid()).cpu().tolist()
    labels=EXPECTED[kind]
    if kind=='sentiment':
        return {'scores':dict(zip(labels,probs)), 'selected':[labels[max(range(len(probs)),key=probs.__getitem__)]]}
    cfg=json.loads((ROOT/'data'/'thresholds.json').read_text())
    if cfg['labels']!=labels: raise ValueError('Threshold labels do not match checkpoint')
    thresholds=dict(zip(labels,cfg['thresholds']))
    return {'scores':dict(zip(labels,probs)), 'selected':[l for l,p in zip(labels,probs) if p>=thresholds[l]], 'thresholds':thresholds}
