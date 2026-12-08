"""Shared tools: C Gupta energy/gradient, relax, parameters, table loading."""
import ctypes, os, json, numpy as np
from scipy.optimize import minimize
H=os.path.dirname(os.path.abspath(__file__))
_lib=ctypes.CDLL(os.path.join(H,'libgupta_exact.dylib'))
_lib.gupta_eg.restype=ctypes.c_double
_lib.gupta_eg.argtypes=[ctypes.c_int,ctypes.POINTER(ctypes.c_double),ctypes.POINTER(ctypes.c_double)]+[ctypes.c_double]*4
PARAMS={'Na':(0.0159554019,0.2911347198,10.13,1.30),'Zn':(0.1477,0.8900,9.689,4.602),
        'Cd':(0.1420,0.8117,10.612,5.206),'Pb':(0.0980,0.9140,9.576,3.648)}
DATA=os.path.join(H,'..','..','data')
def eg(x,prm):
    x=np.ascontiguousarray(x,dtype=float).ravel(); g=np.empty_like(x)
    E=_lib.gupta_eg(len(x)//3,x.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),g.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),*prm)
    return E,g
def relax(x,prm,gtol=1e-8,maxiter=20000):
    r=minimize(lambda y: eg(y,prm),np.ravel(x),jac=True,method='L-BFGS-B',options={'gtol':gtol,'ftol':1e-15,'maxiter':maxiter,'maxcor':30})
    return r.fun,r.x.reshape(-1,3)
def table(m):
    f={'Na':'Na_table.json','Zn':'Zn_table.json','Cd':'Cd_table.json','Pb':'Pb_table.json'}[m]
    return {int(k):float(v) for k,v in json.load(open(os.path.join(DATA,f))).items()}
def posted(m,n):
    d={'Na':'na_points/all','Zn':'zn_points','Cd':'cd_points','Pb':'pb_points'}[m]
    return np.loadtxt(os.path.join(DATA,d,str(n)))
