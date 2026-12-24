# Versão 2 dos detectores: chão medido, altura do quadril em relação ao chão, joelho alto assimétrico. Tudo causal.
import json,re,glob,os,sys,collections,numpy as np
from mov import trechos,W,H,NO,OMB_E,OMB_D,PUL_E,PUL_D,QUA_E,QUA_D,JOE_E,JOE_D,TOR_E,TOR_D
P0=dict(pulo=0.12,pulo_alt=0.95,ag=0.34,joe=0.45,joe_dif=0.25,poli_pes=1.1,janela=2.0)
class Det:
    def __init__(s,P): s.P=P; s.T=None; s.ev=collections.Counter(); s.est={}; s.tm=collections.defaultdict(list); s.en=[]; s.ant=None; s.t_ant=None; s.hist=collections.deque(); s.alt0=None; s.coxa0=None; s.larg=None
    def gat(s,nome,liga,desliga,t):
        e=s.est.get(nome,False)
        if not e and liga: s.est[nome]=True; s.ev[nome]+=1; s.tm[nome].append(t)
        elif e and desliga: s.est[nome]=False
    def passo(s,l,t):
        P=s.P
        if np.isnan(l[0,0]): return
        p=l[:,:2]*[W,H]; ombro=(p[OMB_E]+p[OMB_D])/2; quad=(p[QUA_E]+p[QUA_D])/2
        T=np.linalg.norm(ombro-quad)
        if T<8: return
        dt=(t-s.t_ant) if s.t_ant else 1/30; s.t_ant=t
        s.T=T if s.T is None else max(s.T*(1-0.01*dt),T) if P.get('tmax',1) else s.T+(T-s.T)*0.05; T=s.T   # tronco em pé: máximo recente (dobrar o corpo não muda a régua)
        te,td=p[TOR_E,1]/T,p[TOR_D,1]/T; qy=quad[1]/T
        s.hist.append((t,max(te,td)))
        while s.hist and t-s.hist[0][0]>P['janela']: s.hist.popleft()
        chao=max(v for _,v in s.hist)                      # o ponto mais baixo que um pé tocou na janela
        pe_e,pe_d=chao-te,chao-td; alt=chao-qy            # quanto cada pé está acima do chão; altura do quadril
        no_chao=min(pe_e,pe_d)<0.04
        if no_chao: s.alt0=alt if s.alt0 is None else max(s.alt0-0.02*dt,alt)   # altura em pé: máximo recente com pé no chão
        if s.alt0 is None: return
        # pulo: os DOIS pés fora do chão
        s.gat('pulo', min(pe_e,pe_d)>P['pulo'] and alt>s.alt0*P['pulo_alt'], min(pe_e,pe_d)<P['pulo']*0.4, t)   # e o quadril não pode estar abaixado
        # agachar: quadril bem abaixo da altura em pé, com pé no chão
        s.gat('agacho', no_chao and alt<s.alt0*(1-P['ag']), alt>s.alt0*(1-P['ag']*0.5), t)
        # joelho alto: uma coxa "encurta" na imagem e a outra não
        ce,cd=(p[JOE_E,1]-p[QUA_E,1])/T,(p[JOE_D,1]-p[QUA_D,1])/T
        c0=max(ce,cd); s.coxa0=c0 if s.coxa0 is None else max(s.coxa0-0.02*dt,c0)
        le,ld=1-ce/max(s.coxa0,0.2),1-cd/max(s.coxa0,0.2)
        s.gat('joelhoE', le>P['joe'] and le-ld>P['joe_dif'], le<P['joe']*0.5, t)
        s.gat('joelhoD', ld>P['joe'] and ld-le>P['joe_dif'], ld<P['joe']*0.5, t)
        # polichinelo e braços para cima
        larg=np.linalg.norm(p[OMB_E]-p[OMB_D])/T; s.larg=larg if s.larg is None else s.larg+(larg-s.larg)*0.05
        pes=abs(p[TOR_E,0]-p[TOR_D,0])/T
        alto=(p[PUL_E,1]<p[OMB_E,1]) and (p[PUL_D,1]<p[OMB_D,1]); baixo=(p[PUL_E,1]>quad[1]-0.2*T) and (p[PUL_D,1]>quad[1]-0.2*T)
        s.gat('polichinelo', alto and pes>s.larg*P['poli_pes'], baixo, t)
        s.gat('bracos_cima', alto, baixo, t)
        q=p[[PUL_E,PUL_D,TOR_E,TOR_D]]
        if s.ant is not None: s.en.append(np.mean(np.linalg.norm(q-s.ant,axis=1))/T/dt)
        s.ant=q.copy()
def roda(l,fps,a,b,P,passo=1,aquec=90):
    d=Det(P); ini=max(0,a-aquec)
    for i in range(ini,min(b,len(l)),passo):
        if i>=a and i-passo<a: d.ev.clear(); d.tm.clear(); d.en=[]
        d.passo(l[i],i/fps)
    return d
CH=('pulo','agacho','polichinelo','bracos_cima','joelho')
def avalia(arqs,P,passo=1):
    S={os.path.basename(x['filepath'])[:-4]:x for x in json.load(open('samples.json'))['samples']}
    R=collections.defaultdict(list); cont=[]
    for f in arqs:
        z=np.load(f); l=z['l']; fps=float(z['fps'])
        for nome,a,b,c in trechos(S[os.path.basename(f)[:-4]]):
            d=roda(l,fps,a,b,P,passo); dur=(b-a)/fps
            r={k:d.ev[k]/dur*10 for k in CH if k!='joelho'}; r['joelho']=(d.ev['joelhoE']+d.ev['joelhoD'])/dur*10; r['en']=float(np.median(d.en)) if d.en else 0
            R[nome].append(r)
            for fr,n in c: cont.append((nome,n,{k:sum(1 for x in d.tm[k] if x<=fr/fps) for k in ('pulo','agacho','polichinelo','joelhoE','joelhoD')}))
    return R,cont
def tabela(R):
    print(f"{'exercício':24s} n   pulo  agach polich braços joelho energia")
    for nome,v in sorted(R.items(),key=lambda kv:-len(kv[1])):
        if len(v)<2: continue
        m=lambda k:np.median([x[k] for x in v])
        print(f"{nome:24s}{len(v):2d} "+' '.join(f"{m(k):6.1f}" for k in CH)+f" {m('en'):7.2f}")
if __name__=='__main__':
    P=dict(P0)
    arqs=sorted(glob.glob('kp2/*.npz')); sel=sys.argv[1] if len(sys.argv)>1 else 'todos'
    for kv in sys.argv[2:]:
        k,v=kv.split('='); P[k]=float(v)
    if sel=='dev': arqs=arqs[:12]
    if sel=='teste': arqs=arqs[12:]
    passo=int(P.pop('passo',1))
    R,cont=avalia(arqs,P,passo); print(sel,len(arqs),'sessões',P); tabela(R)
    import itertools
    for nome in sorted(set(c[0] for c in cont)):
        v=[c for c in cont if c[0]==nome]; print('contagem anotada em',nome,len(v),'marcas:', ' '.join(f"{k}: erro médio {np.mean([abs(c[2][k]-c[1]) for c in v]):.1f}" for k in ('pulo','agacho','polichinelo')))
