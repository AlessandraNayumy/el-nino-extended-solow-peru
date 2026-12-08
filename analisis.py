from pathlib import Path
import numpy as np,pandas as pd,matplotlib.pyplot as plt
p=Path(__file__).parent
alpha,beta=.35,.15; sp,sg=.17,.06; dp,dg=.025,.015
# Solución analítica de estado estacionario con L=A=1
Y=((sp/dp)**alpha*(sg/dg)**beta)**(1/(1-alpha-beta)); kp0=sp*Y/dp; kg0=sg*Y/dg
rows=[]
for scenario in ['base','choque','prevencion','reconstruccion']:
    kp,kg=kp0,kg0
    for t in range(81):
        shock=t==8 and scenario!='base'; severity=.5 if scenario=='prevencion' else 1
        A=1-.04*severity if shock else 1
        if shock: kp*=1-.025*severity;kg*=1-.09*severity
        y=A*kp**alpha*kg**beta
        rows.append((scenario,t,kp,kg,y,100*(y/Y-1)))
        extra=.025 if scenario=='reconstruccion' and 9<=t<=16 else 0
        kp=(1-dp)*kp+sp*y;kg=(1-dg)*kg+(sg+extra)*y
out=pd.DataFrame(rows,columns=['escenario','trimestre','capital_privado','capital_publico','producto','brecha_pct']);out.to_csv(p/'escenarios.csv',index=False)
for name,g in out.groupby('escenario'): plt.plot(g.trimestre,g.brecha_pct,label=name)
plt.axvline(8,ls='--',color='gray');plt.ylabel('Brecha respecto a base (%)');plt.xlabel('Trimestre');plt.legend();plt.tight_layout();plt.savefig(p/'escenarios.png',dpi=150)
print(out.groupby('escenario').brecha_pct.min())
