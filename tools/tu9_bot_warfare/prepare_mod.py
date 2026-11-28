"""Prepare a TU9-only Bot Warfare overlay without modifying the TU6 sources."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
FILES=['scripts/mp/bots.gsc','scripts/mp/bots_adapter_codxe.gsc','scripts/mp/bots_menu.gsc',
       'maps/mp/bots/_bot.gsc','maps/mp/bots/_bot_internal.gsc','maps/mp/bots/_bot_script.gsc',
       'maps/mp/bots/_bot_utility.gsc','maps/mp/bots/_menu.gsc','maps/mp/bots/waypoints/_custom_map.gsc']

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'build/tu9/bot_warfare_tu9')
    args=parser.parse_args()
    output=args.output.resolve()
    output.mkdir(parents=True,exist_ok=True)
    helpers=json.loads((HERE/'compatibility-helpers.json').read_text(encoding='utf-8'))
    inputs={}
    for name in FILES:
        source=ROOT/name
        data=source.read_bytes()
        inputs[name]=hashlib.sha256(data).hexdigest()
        text=data.decode('utf-8-sig').replace('\r\n','\n')
        if name.startswith('maps/mp/bots/'):
            text='#include maps\\mp\\bots\\_tu9_compat;\n'+text
        for key in helpers:
            path,function=key.split('::')
            text=re.sub(re.escape(path.replace('/','\\')+'::'+function),lambda _: 'maps\\mp\\bots\\_tu9_compat::'+function,text,flags=re.I)
        text=re.sub(r'(?i)\bgetplayerviewheight\b','getviewheight',text)
        text=re.sub(r'(?i)\] radiusdamage\(','] entityradiusdamage(',text)
        target=output/name
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(text,encoding='utf-8',newline='\r\n')
    for source,name in [(HERE/'init.gsc','scripts/init.gsc'),(HERE/'_tu9_compat.gsc','maps/mp/bots/_tu9_compat.gsc')]:
        shutil.copy2(source,output/name)
    shutil.copytree(ROOT/'scriptdata',output/'scriptdata',dirs_exist_ok=True)
    (output/'source-manifest.json').write_text(json.dumps(inputs,indent=2)+'\n',encoding='utf-8')
    print(output)

if __name__=='__main__': main()
