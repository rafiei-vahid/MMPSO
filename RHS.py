def RHS(DR, NSD, NOW, Col):
    import numpy as np
    with open(DR, "r") as file:
        
        Sim=(file.read().split()[5+Col::3])
        Sim=[float(i) for i in Sim]
        Sim=np.reshape(Sim, -1)
    if len(Sim)==NSD:
        return (Sim[NOW:NSD])
    else:
        Sim=np.NaN*np.empty([NSD-NOW])
        return (Sim)