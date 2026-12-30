"""Four plot types for the group challenge."""
from pathlib import Path
import matplotlib.pyplot as plt
fig, ax = plt.subplots(2,2,figsize=(12,8))
ax[0,0].bar(['Eng','Hindi','Maths','Sci','ICT'],[72,78,48,62,85],color='#087D78')
ax[0,0].set(title='Bar: subject comparison',ylabel='Marks (%)',ylim=(0,100))
ax[0,1].plot(['PT1','PT2','Mid','PT3','Annual'],[42,55,51,72,82],marker='o',color='#087D78')
ax[0,1].set(title='Line: exam trend',ylabel='Marks (%)',ylim=(0,100))
ax[1,0].pie([15,40,30,15],labels=['Excellent','Good','Average','Support'],autopct='%1.0f%%')
ax[1,0].set_title('Pie: 100 students')
ax[1,1].scatter([55,60,65,70,75,80,85,90,95],[35,48,42,58,65,62,78,82,91],color='#087D78')
ax[1,1].set(title='Scatter: attendance and marks',xlabel='Attendance (%)',ylabel='Marks (%)',xlim=(0,100),ylim=(0,100))
fig.tight_layout()
fig.savefig(Path(__file__).with_name('chart_methods.png'),dpi=160)
plt.show()
