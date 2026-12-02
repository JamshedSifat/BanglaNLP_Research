from pathlib import Path
import shutil, argparse
ROOT=Path(__file__).resolve().parent
MODELS=ROOT/'models'
SOURCES={'sentiment':('1K34B6cj3_bwZ3PVJxruVBszZUy8CfCjj','sentnob_weighted_banglabert'), 'emotion':('1zakZaRpLsxgyLvpKdCKzXHFFrRx5CT8u','BanglaBERT_FINAL')}
REQUIRED=['config.json','model.safetensors','tokenizer.json','tokenizer_config.json','special_tokens_map.json','vocab.txt']
def main():
    p=argparse.ArgumentParser(); p.add_argument('--research-folder',type=Path); a=p.parse_args()
    for kind,(fid,name) in SOURCES.items():
        target=MODELS/kind; target.mkdir(parents=True,exist_ok=True)
        if a.research_folder:
            candidates=list(a.research_folder.rglob(name)); source=next((x for x in candidates if x.is_dir()),None)
            if source is None: raise SystemExit(f'Folder {name} not found')
            for f in REQUIRED: shutil.copy2(source/f,target/f)
        else:
            import gdown
            files=gdown.download_folder(id=fid,output=str(target)+'/',quiet=False,remaining_ok=False)
            if files is None: raise SystemExit('Drive download failed. Download original folders manually and use --research-folder.')
        missing=[f for f in REQUIRED if not (target/f).is_file()]
        if missing: raise SystemExit(f'{kind}: missing {missing}. Copy files manually into {target}.')
        print(f'{kind}: files ready')
if __name__=='__main__': main()
