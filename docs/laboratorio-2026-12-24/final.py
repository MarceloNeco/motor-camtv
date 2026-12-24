import json,glob,os,sys,collections,numpy as np
from scipy.signal import find_peaks,savgol_filter
sys.path.insert(0,'code'); import mov2; from mov import trechos,W,H
S={os.path.basename(x['filepath'])[:-4]:x for x in json.load(open('samples.json'))['samples']}
arqs=sorted(glob.glob('kp2/*.npz')); dev,teste=arqs[:12],arqs[12:]
print('sessões:',len(arqs),'| desenvolvimento',len(dev),'| validação (não usadas para afinar)',len(teste))
vis=[1-np.isnan(np.load(f)['l'][:,0,0]).mean() for f in arqs]; print('corpo visto em %.1f %% dos quadros (pior sessão %.1f %%)'%(100*np.mean(vis),100*min(vis)))
for nome,grupo in (('VALIDAÇÃO',teste),('TODAS',arqs)):
    for passo in (1,2,3):
        R,_=mov2.avalia(grupo,mov2.P0,passo); print(f'\n== {nome}, {30//passo} leituras por segundo'); mov2.tabela(R)
    if nome=='VALIDAÇÃO': Rv=R
# contagem: detector ao vivo contra contagem "com calma" (sinal inteiro, suavizado, picos)
def ref(l,a,b,tipo):
    p=l[a:b,:,:2]*[W,H]; ok=~np.isnan(p[:,0,0]); p=p[ok]
    if len(p)<60: return None
    T=np.median(np.linalg.norm((p[:,11]+p[:,12])/2-(p[:,23]+p[:,24])/2,axis=1))
    if tipo=='polichinelo': s=-((p[:,15,1]+p[:,16,1])/2-(p[:,11,1]+p[:,12,1])/2)/T; prom=0.6
    if tipo=='agacho': s=((p[:,23,1]+p[:,24,1])/2)/T; prom=0.35
    if tipo=='pulo': s=-np.maximum(p[:,27,1],p[:,28,1])/T; prom=0.08
    s=savgol_filter(s,7,2); pk,_=find_peaks(s,prominence=prom,distance=6); return len(pk)
print('\n== contagem ao vivo contra contagem com calma (todas as sessões)')
for ex,tipo in (('jumping jacks','polichinelo'),('squats','agacho'),('air jump rope','pulo'),('squat jumps','agacho'),('squat jumps','pulo')):
    for passo in (1,2,3):
        dif=[];tot=0;n=0
        for f in arqs:
            z=np.load(f); l=z['l']; fps=float(z['fps'])
            for nome,a,b,c in trechos(S[os.path.basename(f)[:-4]]):
                if nome!=ex: continue
                r=ref(l,a,b,tipo)
                if not r: continue
                d=mov2.roda(l,fps,a,b,mov2.P0,passo); dif.append(d.ev[tipo]-r); tot+=r; n+=1
        if n: print(f'{ex:16s} detector {tipo:12s} {30//passo:2d}/s: {n:2d} trechos, {tot:4d} repetições de referência, erro médio {np.mean(np.abs(dif)):.1f} por trecho ({100*np.sum(np.abs(dif))/tot:.0f} %), viés {np.mean(dif):+.1f}')
# energia: separa "parado" de "se mexendo"?
en=collections.defaultdict(list)
R,_=mov2.avalia(arqs,mov2.P0)
for k,v in R.items(): en[k]=[x['en'] for x in v]
calmos=['armcrosschest left','armcrosschest right','quad stretch left','quad stretch right','good morning beginner']; agit=['jumping jacks','high knees','butt kickers','air jump rope','quick feet','squat jumps','lunge jumps']
c=[x for k in calmos for x in en[k]]; a=[x for k in agit for x in en[k]]
for lim in (0.6,0.8,1.0,1.2): print(f'energia > {lim}: agitados reconhecidos {100*np.mean(np.array(a)>lim):.0f} % ({len(a)} trechos), calmos confundidos {100*np.mean(np.array(c)>lim):.0f} % ({len(c)} trechos)')
