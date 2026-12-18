"""Generate portfolio figures from the aligned workbook and supplied forecast tables."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/figures'
T=ROOT/'results/tables'
OUT.mkdir(exist_ok=True,parents=True)
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.labelcolor':'#34465a','text.color':'#142b42','axes.edgecolor':'#a4b1be','figure.facecolor':'white'})
blue='#176caa'; teal='#008a83'; navy='#213f60'; grey='#a1abb5'; amber='#b76a22'
def save(fig,name):
    fig.tight_layout()
    fig.savefig(OUT/name,dpi=180,bbox_inches='tight',facecolor='white')
    plt.close(fig)
b=pd.read_excel(ROOT/'data/BankOfCanada_Complete_Data_With_CPI.xlsx',parse_dates=['date'])
f=pd.read_csv(T/'30_cpi_all_models_forecasts.csv',parse_dates=['Target'])
fig,ax=plt.subplots(figsize=(9,4.1))
for col,label,color in [('V122667761','Credit cards',blue),('V122667759','Personal loans',amber),('V122667763','Unsecured lines of credit',teal)]:
    ax.plot(b.date,100*b[col]/b.V122667758,label=label,color=color,lw=2)
ax.axvspan(pd.Timestamp('2020-03-01'),pd.Timestamp('2022-01-01'),color='#dde8f1',alpha=.7,zorder=0,label='Defined COVID-era period')
ax.set(title='Canadian consumer-credit composition | July 2016–July 2026',ylabel='Share of non-mortgage credit (%)')
ax.grid(axis='y',alpha=.2);ax.legend(loc='upper center',bbox_to_anchor=(.5,-.15),ncol=2,frameon=False)
save(fig,'credit_share_trends.png')
fig,ax=plt.subplots(figsize=(9,4.1))
ax.plot(f.Target,f.Actual,label='Actual',color=navy,lw=2.8)
ax.plot(f.Target,f.M1,label='M1 · no-change',color=grey,lw=1.6,ls='--')
ax.plot(f.Target,f.M2,label='M2 · rate spread',color=blue,lw=1.8)
ax.plot(f.Target,f.M2_CPI,label='M2 + prior-month CPI',color=teal,lw=1.8)
ax.set(title='Three-month-ahead forecasts | 53 matched target months',ylabel='Credit-card share (%)')
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=8));ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
ax.grid(axis='y',alpha=.2);ax.legend(loc='upper center',bbox_to_anchor=(.5,-.16),ncol=2,frameon=False)
save(fig,'actual_vs_forecasts.png')
scores=pd.read_csv(T/'31_cpi_all_models_accuracy.csv')
fig,ax=plt.subplots(figsize=(8,4.1))
x=list(range(4))
a=ax.bar([v-.18 for v in x],scores.OriginalRMSE,width=.36,color=blue,label='Original specification')
d=ax.bar([v+.18 for v in x],scores.WithCPIRMSE,width=.36,color=teal,label='With prior-month CPI')
for bars in [a,d]:ax.bar_label(bars,fmt='%.3f',padding=3,fontsize=9)
ax.set(xticks=x,xticklabels=scores.OriginalModel,ylabel='RMSE (percentage points)',ylim=(0,.57),title='CPI improves some, but not all, forecasting models')
ax.grid(axis='y',alpha=.15);ax.legend(frameon=False,loc='upper left')
save(fig,'model_accuracy.png')
sub=pd.read_csv(T/'32_cpi_all_models_subperiods.csv')
m1=sub[sub.OriginalModel.eq('M1')]
m2=sub[sub.OriginalModel.eq('M2')]
fig,ax=plt.subplots(figsize=(8,4))
for offset,values,label,color in [(-.24,m1.OriginalRMSE,'M1',grey),(0,m2.OriginalRMSE,'M2',blue),(.24,m2.WithCPIRMSE,'M2 + CPI',teal)]:
    bars=ax.bar([i+offset for i in range(2)],values,width=.22,label=label,color=color);ax.bar_label(bars,fmt='%.3f',padding=3,fontsize=10)
ax.set(xticks=[0,1],xticklabels=['Mar 2022–Dec 2023 (22)','Jan 2024–Jul 2026 (31)'],ylabel='RMSE (percentage points)',ylim=(0,.44),title='Model ranking changes across evaluation periods')
ax.legend(frameon=False,loc='upper right');ax.grid(axis='y',alpha=.15)
save(fig,'subperiod_accuracy.png')
