"""The one upload-kit format for every video, reel and short (chairperson, 24 Dec 2026).
build(out_dir, title, h1, lede, checks, items) writes out_dir/index.html; publish the folder as a page LINK, not as a file."""
import json,os,html
T=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'upload_kit_template.html')).read()
opts=lambda h,m,*i:dict(h=h,type='opts',max=m,items=list(i))
text=lambda h,m,t:dict(h=h,type='text',max=m,text=t.strip())
tags=lambda s:dict(h='Tags',type='tags',max=500,items=[x.strip() for x in s.split(',') if x.strip()])
def item(id,tab,name,when,thumbs,titles,desc,tag,pin,fb,ig_title,ig_cap,cover,poll,long=False):
    return dict(id=id,tab=tab,name=name,when=when,thumbs=thumbs,k=[
     dict(name='YouTube',color='#e8231b',sub='पूरा video। Title 100 characters तक।' if long else 'Shorts के लिए। Title 100 characters तक।',fields=[opts(f'Title ({len(titles)} options)',100,*titles),text('Description',5000,desc),tags(tag),text('Pinned comment',500,pin)]),
     dict(name='Facebook',color='#1877f2',sub='Video या Reel post के साथ।',fields=[text('Post text',2200,fb)]),
     dict(name='Instagram',color='#c13584',sub='Caption 2,200 characters तक, hashtags 3–5।',fields=[opts('Reel title',100,ig_title),text('Caption',2200,ig_cap),opts('Cover text (Reel grid)',60,cover),opts('Story sticker / Poll',100,poll)])])
def build(out,title,h1,lede,checks,items):
    for it in items:
        for p in it['k']:
            for f in p['fields']:
                for v in ([', '.join(f['items'])] if f['type']=='tags' else f.get('items') or [f['text']]):
                    assert len(v)<=f['max'],(it['id'],f['h'],len(v)); assert not(p['name']=='YouTube' and set('<>')&set(v)),(it['id'],f['h'])
    s=T
    for k,v in dict(__TITLE__=html.escape(title),__H1__=html.escape(h1),__LEDE__=html.escape(lede),__CHECK__=''.join(f'<li>{html.escape(c)}</li>' for c in checks),__DATA__=json.dumps(items,ensure_ascii=False,indent=1).replace('</','<\\/')).items(): s=s.replace(k,v)
    os.makedirs(out,exist_ok=True); open(os.path.join(out,'index.html'),'w').write(s)
