import json,math,os,datetime,urllib.request as U
USER='Arjunsanthosh09';C='#2ee6c0'
def get(p):
    h={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN']} if os.getenv('GITHUB_TOKEN') else {}
    return json.load(U.urlopen(U.Request('https://api.github.com/'+p,headers=h)))
repos=[r for r in get(f'users/{USER}/repos?per_page=100') if not r['fork']]
tot={}
for r in repos:
    for k,v in get(f"repos/{USER}/{r['name']}/languages").items():tot[k]=tot.get(k,0)+v
s=sum(tot.values());top=sorted(tot.items(),key=lambda x:-x[1])[:5]
def T(x,y,t,sz=15,c='#fff',a='start'):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}">{t}</text>'
n=len(top);mx=math.sqrt(top[0][1])
def pt(i,r):
    a=-math.pi/2+2*math.pi*i/n;return 250+r*math.cos(a),200+r*math.sin(a)
def poly(rs,extra):return '<polygon points="'+' '.join('%.1f,%.1f'%pt(i,r) for i,r in enumerate(rs))+f'" {extra}/>'
o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 500" font-family="Segoe UI,Arial"><rect width="1000" height="500" rx="10" fill="#0d1117"/>'
for x,y,w,h in ((10,10,485,370),(505,10,485,370),(10,390,980,100)):o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="#ccc"/>'
o+=T(30,44,'Language radar',19,C)+T(525,44,'Top languages',19,C)
for k in (30,60,90,120):o+=poly([k]*n,'fill="none" stroke="#333"')
o+=poly([120*math.sqrt(v)/mx for _,v in top],f'fill="{C}" fill-opacity=".25" stroke="{C}" stroke-width="3"')
for i,(k,v) in enumerate(top):
    x,y=pt(i,145);o+=T(x,y+5,k,14,a='middle')
    yy=90+i*58;p=100*v/s
    o+=T(525,yy,k)+T(970,yy,f'{p:.1f}%',15,C,'end')+f'<rect x="525" y="{yy+12}" width="{4.45*p:.0f}" height="5" fill="{C}"/>'
o+=T(30,365,'Square-root scale. Updated '+str(datetime.date.today()),12,'#999')
for i,(l,v) in enumerate((('Repositories',len(repos)),('Stars received',sum(r['stargazers_count'] for r in repos)),('Languages',len(tot)))):
    o+=T(40+i*330,428,l)+T(40+i*330,468,v,30,C)
open('stats.svg','w').write(o+'</svg>')
