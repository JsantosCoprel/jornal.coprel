import random, json
words = {
"ENERGIA":"O que a Coprel distribui e que move casas e indústrias",
"FIBRA":"Cabo de vidro que leva internet na velocidade da luz",
"SOLAR":"Tipo de energia captada pelos painéis no telhado",
"EOLICA":"Energia gerada pelo vento",
"USINA":"Local onde a energia é produzida",
"ANTENA":"Equipamento que transmite sinal no ar",
"MODEM":"Aparelho que conecta sua casa à internet",
"SINAL":"Wi-Fi fraco é falta de ...",
"TARIFA":"Valor cobrado por kWh na conta de luz",
"MEDIDOR":"Relógio que mede o consumo de luz",
"WATT":"Unidade de potência elétrica",
"VOLT":"Unidade de tensão elétrica",
"REDE":"Conjunto de cabos e postes que leva a energia",
"POSTE":"Sustenta os fios na rua",
"COOPERADO":"Dono e usuário de uma cooperativa",
"CABO":"Fio protegido que conduz eletricidade ou dados",
"RAIO":"Descarga elétrica da tempestade",
"TORRE":"Estrutura alta que sustenta antenas",
}
def build(seed):
    random.seed(seed)
    ws=list(words); random.shuffle(ws); ws.sort(key=lambda w:-len(w))
    N=15; g={}; placed=[]
    def can(w,r,c,d):
        dr,dc=(0,1) if d=='A' else (1,0)
        if (r-dr,c-dc) in g or (r+dr*len(w),c+dc*len(w)) in g: return False
        cross=0
        for i,ch in enumerate(w):
            p=(r+dr*i,c+dc*i)
            if not(0<=p[0]<N and 0<=p[1]<N): return False
            if p in g:
                if g[p]!=ch: return False
                cross+=1
            else:
                for q in ((p[0]+dc,p[1]+dr),(p[0]-dc,p[1]-dr)):
                    if q in g: return False
        return cross>0 or not g
    w=ws[0]; r=N//2; c=(N-len(w))//2
    for i,ch in enumerate(w): g[(r,c+i)]=ch
    placed.append((w,r,c,'A'))
    for w in ws[1:]:
        opts=[]
        for r in range(N):
            for c in range(N):
                for d in 'AD':
                    if can(w,r,c,d) and g:
                        # require crossing
                        dr,dc=(0,1) if d=='A' else (1,0)
                        if any((r+dr*i,c+dc*i) in g for i in range(len(w))): opts.append((r,c,d))
        if opts:
            r,c,d=random.choice(opts); dr,dc=(0,1) if d=='A' else (1,0)
            for i,ch in enumerate(w): g[(r+dr*i,c+dc*i)]=ch
            placed.append((w,r,c,d))
    return g,placed
best=None
for s in range(400):
    g,p=build(s)
    if not best or len(p)>len(best[1]): best=(g,p)
g,p=best
rs=[k[0] for k in g]; cs=[k[1] for k in g]
r0,c0=min(rs),min(cs); H=max(rs)-r0+1; W=max(cs)-c0+1
p=[(w,r-r0,c-c0,d) for w,r,c,d in p]
for r in range(H): print(''.join(g.get((r+r0,c+c0),'.') for c in range(W)))
# numbering
starts={}
n=0; items=[]
for w,r,c,d in sorted(p,key=lambda x:(x[1],x[2],x[3])):
    if (r,c) not in starts: n+=1; starts[(r,c)]=n
    items.append({"n":starts[(r,c)],"d":d,"r":r,"c":c,"a":w,"q":words[w]})
json.dump({"h":H,"w":W,"items":items},open("cw.json","w"),ensure_ascii=False)
print(H,W,len(items))
