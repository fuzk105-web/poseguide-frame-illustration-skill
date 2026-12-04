"""Portable rendering and inspection mechanics; never approves visual quality."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,math,shutil,sys
import numpy as np
from PIL import Image,ImageDraw

def dump(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def visible(im):
    a=np.asarray(im.convert('RGBA')).astype(np.float32)
    a[:,:,:3]*=a[:,:,3:4]/255
    return np.rint(a).astype(np.uint8)
def digest(im):return hashlib.sha256(visible(im).tobytes()).hexdigest()
def source(folder):
    m=json.loads((folder/'sequence.json').read_text(encoding='utf-8'))
    frames=[]
    for name in m['frames']:
        p=(folder/name).resolve();assert p.is_relative_to(folder.resolve())
        with Image.open(p) as im:frames.append(im.convert('RGBA'))
    assert len(frames)==len(m['durations']) and len(frames)>1
    assert len({f.size for f in frames})==1
    return m,frames
def render(module_path,out):
    if out.exists():raise FileExistsError(out)
    sys.path.insert(0,str(module_path.resolve().parent))
    spec=importlib.util.spec_from_file_location('authored_frame_module',module_path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    count=int(module.FRAME_COUNT);assert count>1
    durations=getattr(module,'durations',None)
    if durations is None:durations=[module.DURATION]*count
    durations=[int(d) for d in durations]
    assert len(durations)==count and min(durations)>0
    out.mkdir(parents=True);(out/'frames').mkdir();shutil.copyfile(module_path,out/'authored-source.py')
    names=[];size=None
    for i in range(count):
        im=module.render(i);assert isinstance(im,Image.Image) and im.mode=='RGBA'
        if size is None:size=im.size
        assert im.size==size
        name=f'frames/{i:04}.png';im.save(out/name);names.append(name)
    m={'frames':names,'durations':durations,'size':size,'sourceModuleSHA256':hashlib.sha256(module_path.read_bytes()).hexdigest(),'artworkAccepted':False}
    dump(out/'sequence.json',m)
    print(json.dumps({'sourceFrames':count,'durationMs':sum(durations),'directory':str(out),'artworkAccepted':False}))
def review(folder,photo_path,out):
    if out.exists():raise FileExistsError(out)
    m,frames=source(folder);out.mkdir(parents=True)
    with Image.open(photo_path) as original:
        photo=original.convert('RGBA').resize(frames[0].size,Image.Resampling.LANCZOS)
    w=256;h=round(w*photo.height/photo.width)
    for page in range(math.ceil(len(frames)/12)):
        board=Image.new('RGB',(w*4,(h+24)*3),'#e7e4dc');d=ImageDraw.Draw(board)
        for j in range(12):
            i=page*12+j
            if i>=len(frames):break
            f=Image.alpha_composite(photo,frames[i]).resize((w,h),Image.Resampling.LANCZOS)
            x=j%4*w;y=j//4*(h+24);board.paste(f,(x,y));d.text((x+6,y+h+3),f'{i} / {m["durations"][i]}ms',fill='#202a26')
        board.save(out/f'all-{page+1:03}.jpg',quality=95)
    indices=sorted({0,len(frames)//2,len(frames)-1})
    board=Image.new('RGB',(w*3,(h+24)*len(indices)),'#999999');d=ImageDraw.Draw(board)
    for row,i in enumerate(indices):
        for col,color in enumerate(['#ffffff','#20252b','#888888']):
            bg=Image.new('RGBA',frames[i].size,color)
            f=Image.alpha_composite(bg,frames[i]).resize((w,h),Image.Resampling.LANCZOS)
            board.paste(f,(col*w,row*(h+24)));d.text((col*w+6,row*(h+24)+h+3),str(i),fill='#000000')
    board.save(out/'alpha-backgrounds.jpg',quality=95)
    prev=None;first=visible(frames[0]);changes=[];hashes=[]
    for f in frames:
        v=visible(f);hashes.append(hashlib.sha256(v.tobytes()).hexdigest())
        if prev is not None:changes.append(float(np.abs(v.astype(float)-prev.astype(float)).mean()))
        prev=v
    seam=np.abs(first.astype(float)-prev.astype(float))
    metrics={'sourceFrames':len(frames),'durationMs':sum(m['durations']),'uniqueVisibleExposures':len(set(hashes)),'seamChangedPixels':int(np.count_nonzero(seam.max(axis=2))),'seamMeanError':float(seam.mean()),'largestAdjacentMean':max(changes),'largestChangeAfterFrame':int(np.argmax(changes)),'artworkAccepted':False,'allFramesVisuallyInspected':False,'deviceValidated':False}
    dump(out/'measurements.json',metrics);print(json.dumps(metrics))
def audit(path):
    with Image.open(path) as im:
        durations=[];hashes=[];mins=[];maxs=[]
        for i in range(getattr(im,'n_frames',1)):
            im.seek(i);f=im.convert('RGBA');durations.append(int(im.info.get('duration',0)));hashes.append(digest(f));ext=f.getchannel('A').getextrema();mins.append(ext[0]);maxs.append(ext[1])
        return {'file':str(path),'bytes':path.stat().st_size,'size':list(im.size),'decodedFrames':len(hashes),'durationMs':sum(durations),'frameDurations':durations,'uniqueVisibleDecodedFrames':len(set(hashes)),'minAlpha':min(mins),'maxAlpha':max(maxs),'artworkAccepted':False,'deviceValidated':False}
def export(folder,path,quality,lossless,longedge):
    if path.exists():raise FileExistsError(path)
    if path.suffix.lower()!='.webp':raise ValueError('This helper exports WebP only; GIF requires separate transparency inspection.')
    m,frames=source(folder)
    if longedge:
        scale=longedge/max(frames[0].size);size=tuple(max(1,round(n*scale)) for n in frames[0].size)
        frames=[f.resize(size,Image.Resampling.LANCZOS) for f in frames]
    path.parent.mkdir(parents=True,exist_ok=True)
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=m['durations'],loop=0,lossless=lossless,quality=quality,method=4)
    metrics=audit(path);metrics['sourceFrames']=len(frames);metrics['sourceDurationMs']=sum(m['durations'])
    assert metrics['durationMs']==metrics['sourceDurationMs'],'Unexpected encoded timing change'
    dump(path.with_suffix('.audit.json'),metrics);print(json.dumps(metrics))
def main():
    ap=argparse.ArgumentParser();sub=ap.add_subparsers(dest='command',required=True)
    r=sub.add_parser('render');r.add_argument('module',type=Path);r.add_argument('out',type=Path)
    r=sub.add_parser('review');r.add_argument('folder',type=Path);r.add_argument('photo',type=Path);r.add_argument('out',type=Path)
    r=sub.add_parser('export');r.add_argument('folder',type=Path);r.add_argument('output',type=Path);r.add_argument('--quality',type=float,default=90);r.add_argument('--lossless',action='store_true');r.add_argument('--longedge',type=int)
    r=sub.add_parser('audit');r.add_argument('file',type=Path)
    a=ap.parse_args()
    if a.command=='render':render(a.module,a.out)
    elif a.command=='review':review(a.folder,a.photo,a.out)
    elif a.command=='export':export(a.folder,a.output,a.quality,a.lossless,a.longedge)
    else:print(json.dumps(audit(a.file)))
if __name__=='__main__':main()
