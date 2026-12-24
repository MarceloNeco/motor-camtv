# Detectores de movimento "de jogo", causais (só olham o passado), em unidades de tronco. Avaliação em trechos rotulados.
import json,re,glob,os,sys,collections,numpy as np
W,H=360,640
NO,OMB_E,OMB_D,COT_E,COT_D,PUL_E,PUL_D,QUA_E,QUA_D,JOE_E,JOE_D,TOR_E,TOR_D=0,11,12,13,14,15,16,23,24,25,26,27,28
def trechos(x):
    d=sorted(x['feedback_events']['detections'],key=lambda d:d['support'][0]); tr=[t for t in d if t.get('is_transition')]; out=[]
    for i,t in enumerate(tr):
        m=re.match(r"(?:First up are|Moving on to) (.+?)!",t['label'])
        if not m or i+1>=len(tr): continue
        a,b=t['support'][1]+45,tr[i+1]['support'][0]-15   # pula 1,5 s depois do anúncio
        cont=[(f['support'][0],int(re.search(r"\d+",f['label']).group())) for f in d if a<=f['support'][0]<=b+90 and not f.get('is_transition') and (re.fullmatch(r"\d+",f['label'].strip()) or re.search(r"at \d+ reps",f['label']))]
        if b-a>150: out.append((m.group(1),a,b,cont))
    return out
class Det:
    """Estado de todos os detectores; passo(l,t) recebe 33 pontos [x,y,z,vis] normalizados e o tempo em s."""
    def __init__(s,P): s.P=P; s.ant=None; s.base=None; s.T=None; s.ev=collections.Counter(); s.est={}; s.tempos=collections.defaultdict(list); s.en=[]; s.t_ant=None; s.larg=None
    def passo(s,l,t):
        P=s.P
        if np.isnan(l[0,0]): return
        p=l[:,:2]*[W,H]; ombro=(p[OMB_E]+p[OMB_D])/2; quad=(p[QUA_E]+p[QUA_D])/2
        T=np.linalg.norm(ombro-quad)
        if T<8: return
        s.T=T if s.T is None else s.T+(T-s.T)*0.05      # tronco suavizado (agachar encurta um pouco)
        T=s.T; dt=(t-s.t_ant) if s.t_ant else 1/30; s.t_ant=t
        qy=quad[1]/T; ty=(p[TOR_E,1]+p[TOR_D,1])/2/T
        a=1-np.exp(-dt/P['tau'])
        if s.base is None: s.base={'q':qy,'t':ty}
        # linha de base lenta: "em pé parado"; sobe devagar para não seguir o agachamento
        s.base['q']+= (qy-s.base['q'])*a; s.base['t']+=(ty-s.base['t'])*a
        sub=s.base['q']-qy; pe=s.base['t']-ty            # positivo = subiu
        # --- pulo: quadril E tornozelos sobem juntos
        def gat(nome,liga,desliga):
            e=s.est.get(nome,False)
            if not e and liga: s.est[nome]=True; s.ev[nome]+=1; s.tempos[nome].append(t)
            elif e and desliga: s.est[nome]=False
        gat('pulo', sub>P['pulo_q'] and pe>P['pulo_t'], sub<P['pulo_q']*0.4)
        # --- agachar: quadril desce E joelho dobra (ângulo no plano da imagem)
        def ang(a,b,c):
            u=p[a]-p[b]; v=p[c]-p[b]; return np.degrees(np.arccos(np.clip(np.dot(u,v)/(np.linalg.norm(u)*np.linalg.norm(v)+1e-6),-1,1)))
        joelho=min(ang(QUA_E,JOE_E,TOR_E),ang(QUA_D,JOE_D,TOR_D))
        coxa=((p[JOE_E,1]-p[QUA_E,1])+(p[JOE_D,1]-p[QUA_D,1]))/2/T     # altura da coxa na imagem; encolhe ao agachar de frente
        s.coxa0=max(getattr(s,'coxa0',coxa)*0.999,coxa)
        gat('agacho', (-sub>P['ag_q']) and coxa<s.coxa0*P['ag_coxa'], (-sub<P['ag_q']*0.4))
        # --- polichinelo: braços acima dos ombros + pés afastados  /  braços abaixo
        larg=np.linalg.norm(p[OMB_E]-p[OMB_D])/T; pes=abs(p[TOR_E,0]-p[TOR_D,0])/T
        s.larg=larg if s.larg is None else s.larg+(larg-s.larg)*0.05
        alto=(p[PUL_E,1]<p[OMB_E,1]) and (p[PUL_D,1]<p[OMB_D,1]); baixo=(p[PUL_E,1]>quad[1]-0.2*T) and (p[PUL_D,1]>quad[1]-0.2*T)
        gat('polichinelo', alto and pes>s.larg*P['poli_pes'], baixo)
        gat('bracos_cima', alto, baixo)
        # --- joelho alto, alternado: joelho sobe mais que metade da coxa
        for lado,(q,j) in (('E',(QUA_E,JOE_E)),('D',(QUA_D,JOE_D))):
            lev=1-(p[j,1]-p[q,1])/T/max(s.coxa0,0.2)       # 0 = perna reta, 1 = joelho na altura do quadril
            gat('joelho'+lado, lev>P['joe'], lev<P['joe']*0.5)
        # --- energia: velocidade média de punhos e tornozelos, em troncos por segundo
        if s.ant is not None: s.en.append(np.mean(np.linalg.norm(p[[PUL_E,PUL_D,TOR_E,TOR_D]]-s.ant,axis=1))/T/dt)
        s.ant=p[[PUL_E,PUL_D,TOR_E,TOR_D]].copy()
P0=dict(tau=1.2,pulo_q=0.10,pulo_t=0.06,ag_q=0.22,ag_coxa=0.75,poli_pes=1.5,joe=0.45)
def roda(l,fps,a,b,P,passo=1,aquec=60):
    d=Det(P); ini=max(0,a-aquec)
    for i in range(ini,min(b,len(l)),passo):
        if i==a: d.ev.clear(); d.tempos.clear(); d.en=[]
        d.passo(l[i],i/fps)
    return d
if __name__=='__main__':
    S={os.path.basename(x['filepath'])[:-4]:x for x in json.load(open('samples.json'))['samples']}
    P=dict(P0); 
    for kv in sys.argv[1:]:
        k,v=kv.split('='); P[k]=float(v)
    R=collections.defaultdict(list); vis=[]
    for f in sorted(glob.glob('kp2/*.npz')):
        z=np.load(f); l=z['l']; fps=float(z['fps']); vis.append(1-np.isnan(l[:,0,0]).mean())
        for nome,a,b,cont in trechos(S[os.path.basename(f)[:-4]]):
            d=roda(l,fps,a,b,P); dur=(b-a)/fps
            R[nome].append({k:d.ev[k]/dur*10 for k in ('pulo','agacho','polichinelo','bracos_cima','joelhoE','joelhoD')}|{'en':float(np.median(d.en)) if d.en else 0})
    print('sessões',len(vis),'corpo visto em',round(100*np.mean(vis),1),'% dos quadros')
    print(f"{'exercício':26s} n   pulo  agach  polich braços joelho  energia   (eventos a cada 10 s, mediana)")
    for nome,v in sorted(R.items(),key=lambda kv:-len(kv[1])):
        m=lambda k:np.median([x[k] for x in v])
        print(f"{nome:26s}{len(v):2d} {m('pulo'):6.1f} {m('agacho'):6.1f} {m('polichinelo'):6.1f} {m('bracos_cima'):6.1f} {np.median([x['joelhoE']+x['joelhoD'] for x in v]):6.1f} {m('en'):8.2f}")
