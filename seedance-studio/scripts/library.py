"""Local Seedance library. Reading/searching is read-only. --build refreshes one HTML page."""
import argparse, json, re, sys, os, tempfile
from pathlib import Path
PAGE = "00-制作导航.html"


def files(root, folder):
    if not folder.is_dir() or folder.is_symlink() or folder.resolve() != folder:
        return
    for base, dirs, names in os.walk(folder, followlinks=False):
        base = Path(base)
        dirs[:] = sorted(d for d in dirs if not d.startswith(".")
                         and not (base/d).is_symlink() and (base/d).resolve() == base/d)
        for name in sorted(names):
            p = base/name
            if not name.startswith((".", "~$")) and not p.is_symlink() and p.is_file() and p.resolve().is_relative_to(root):
                yield p


def reports(root):
    grouped = {}
    for file in files(root, root / "seedance"):
        if file.suffix.casefold() != ".md":
            continue
        try:
            text = file.read_text(encoding="utf-8-sig")
        except (UnicodeError, OSError):
            print("跳过不可读的报告", file.name, file=sys.stderr)
            continue
        chunks = re.split(r"(?m)^##[ \t]+音频转录文字[ \t]*$", text, maxsplit=1)
        if len(chunks) != 2:
            print("跳过缺少转录标题的报告", file.name, file=sys.stderr)
            continue
        meta, transcript = chunks
        transcript = re.split(r"(?m)^##[ \t]+", transcript, maxsplit=1)[0]
        rel = file.relative_to(root)
        group = rel.parts[1] if len(rel.parts) > 2 else "教程"
        idmatch = re.search(r"BV[A-Za-z0-9]{10}", meta)
        bv = idmatch[0] if idmatch else rel.as_posix()
        title = re.search(r"(?m)^- \*\*标题\*\*[：:][ \t]*(.+)", meta)
        title = title[1].strip() if title else file.stem
        parts = []
        blocks = re.split(r"(?m)^### +", transcript)
        if blocks[0].strip():
            blocks.insert(1, "正文\n" + blocks[0])
        for section in blocks[1:]:
            name,_,body=section.partition('\n')
            body=re.sub(r'(?m)^(?:\x60{3}\w*|---)\s*$','',body).strip()
            if body and not body.startswith('*无转录'):
                parts.append([name.strip() if name.strip()!=bv else '',body])
        item=dict(id=bv, title=title,group=group,parts=parts,paths=[file.relative_to(root).as_posix()],
                  size=sum(len(b) for _,b in parts))
        if bv in grouped:
            old=grouped[bv]
            best,other=(item,old) if item['size']>old['size'] else (old,item)
            best['paths']+=other['paths']
            item=best
        grouped[bv]=item
    return list(grouped.values())

def assets(root):
    for p in files(root,root):
        rel=p.relative_to(root)
        ext=p.suffix.casefold()
        if ext not in ('.png','.jpg','.jpeg','.webp','.mp4','.mov','.txt','.docx','.wav','.mp3'):continue
        group = rel.parts[0] if len(rel.parts)>1 else '流程与模板'
        role = rel.parts[-2] if len(rel.parts)>2 else ext[1:].upper()
        yield dict(title=p.stem,path=rel.as_posix(),group=group,role=role,ext=ext[1:],mb=round(p.stat().st_size/1048576,2))

def rank(d,keys):
    head=' '.join([d['title'],d['id'],d['group']]).casefold()
    parts=[(n+'\n'+b).casefold() for n,b in d['parts']]
    full=head+'\n'+'\n'.join(parts)
    if not all(q in full for q in keys):return None
    score=sum(12*(q in head)+min(5,full.count(q)) for q in keys)
    best=max(range(len(parts)),key=lambda i:sum((8 if q in d['parts'][i][0].casefold() else 0)+4*(q in parts[i])+min(3,parts[i].count(q)) for q in keys),default=-1)
    return score,best

def build(root,docs,media):
    page=root/PAGE
    marker='<!-- seedance-studio-local-v1 -->'
    if page.is_symlink() or (page.exists() and not page.read_text(encoding='utf-8').startswith('<!doctype html>'+marker)):
        sys.exit("同名文件不属于此工具，未覆盖")
    if not docs and not media:sys.exit("没有可索引的资料，未更新")
    data=json.dumps(dict(docs=docs,media=media),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    template=Path(__file__).with_name('library.html').read_text(encoding='utf-8')
    assert marker in template[:120] and template.count('__LOCAL_DATA__')==1
    with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',dir=root,delete=False) as out:
        out.write(template.replace('__LOCAL_DATA__',data))
    os.replace(out.name,page)
    print(page, len(docs),'个视频条目',sum(len(d['paths']) for d in docs),'份报告',len(media),'份素材与文档')

def main():
    sys.stdout.reconfigure(encoding='utf-8')
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('query',nargs='*')
    a.add_argument('--root',type=Path,required=True,help='只包含准备索引的资料的目录')
    a.add_argument('--build',action='store_true')
    a.add_argument('--assets',action='store_true')
    a.add_argument('--group',default='')
    a.add_argument('--limit',type=int,default=4)
    a.add_argument('--part',type=int,help='分段序号，从 1 开始')
    a.add_argument('--offset',type=int,default=0,help='从指定字符开始读')
    a.add_argument('--length',type=int,default=220)
    args=a.parse_args()
    root=args.root.expanduser().resolve()
    if root == root.parent or root == Path.home().resolve():sys.exit('请选择专门的资料子目录')
    if not root.is_dir():sys.exit("资料盘未连接或位置有变，请指定 --root")
    keys=' '.join(args.query).casefold().split()
    limit=max(1,args.limit)
    if args.build:
        build(root,reports(root),list(assets(root)))
        return
    if args.assets:
        found=[d['path'] for d in assets(root) if args.group in d['group'] and all(k in d['path'].casefold() for k in keys)]
        print(*found[:limit],sep='\n')
        print('匹配',len(found),'项')
        return
    results=[]
    for d in reports(root):
        if args.group not in d['group']:continue
        hit=rank(d,keys)
        if hit is not None:results.append((*hit,d))
    print('匹配',len(results),'个视频')
    for score,i,d in sorted(results,key=lambda x:-x[0])[:limit]:
        print('\n',d['id'],d['title'],d['group'])
        print(*d['paths'],sep='\n')
        if args.part is not None:i=args.part-1
        if not d['parts']:print('无转录');continue
        if not 0<=i<len(d['parts']):print('分段超出范围');continue
        n,t=d['parts'][i]
        pos=min((t.casefold().index(q) for q in keys if q in t.casefold()),default=0)
        start=max(0,args.offset if args.part is not None or args.offset else pos-65)
        print(f"第 {i+1}/{len(d['parts'])} 段 {n} 从第 {start} 字符起")
        print(t[start:start+max(1,args.length)])
if __name__=='__main__':main()
