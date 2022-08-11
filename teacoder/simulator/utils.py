import numpy as np
import scipy
import scipy.interpolate

def get_error_function(
        x:np.ndarray = np.array([0,2,4,5,6,7,20]),
        y:np.ndarray = np.array([0,0,.2,.5,.8,1.,1.]), 
    ):
    x = np.array(x)
    y = np.array(y)
    
    s = scipy.interpolate.interp1d(x,y,kind = "linear")
    return s
    pass

class error_function2:
    def __init__(
        self,
        x:np.ndarray = np.array([0,2,4,5,6,7,20]),
        y:np.ndarray = np.array([0,0,.2,.5,.8,1.,1.]),     
    ) -> None:
        x = np.array(x)
        y = np.array(y)

        self.inter = scipy.interpolate.splrep(x, y, s = 1e-5)
        
    def __call__(
        self, 
        x:np.ndarray = np.arange(20),
    ):
        return np.maximum(scipy.interpolate.splev(x, self.inter),0)