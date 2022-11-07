import numpy as np
from scipy.stats import norm
import math
def get_group_err(err_group):
    err_group = np.array(err_group, dtype=np.float64)
    n = err_group.shape[0]
    dp = np.zeros((n + 1 , n + 1))
    dp[0,0] = 1
    for i in range(1,n+1):
        dp[i] = dp[i-1] * err_group[i-1]
        dp[i, 1:] += dp[i-1, : -1] * (1-err_group[i-1])
    return dp[n]


def get_system_error(err_list, n, k):
    err_list = np.array(err_list, dtype=np.float64)
    ans = 1.
    for i in range(0, err_list.shape[0], n):
        err_group = err_list[i: i+n]
        nn = err_group.shape[0]
        kk = k+nn-n
        if kk <= 0:
            print("error: get_system_error")
            continue
        acc = get_group_err(err_list[i: i+n])
        acc_k = np.sum(acc[kk:])
        # print(acc_k)
        ans = ans* acc_k
    return 1-ans
    pass

def simple_group_err(err_prob:float, n:int, k:int, _var:float = None):
    if _var is None: _var = (1.-err_prob)*err_prob
    
    v_mean = (1-err_prob)*n
    v_var = _var*n
    
    v_s = math.sqrt(v_var)
    
    v_offset = (k-.5 - v_mean) / v_s
    
    return norm.cdf(v_offset)
    
    

def simple_system_error(err_list, n:int, k:int):
    """a substitution and approximation of "get_system_error" function

    Args:
        err_list (_type_): _description_
        n (int): _description_
        k (int): _description_

    Returns:
        _type_: _description_
    """
    err_list = np.array(err_list, dtype=np.float64)    
    ans = 1.
    for i in range(0, err_list.shape[0], n):
        err_group = err_list[i: i+n]
        nn = err_group.shape[0]
        kk = k+nn-n
        err_prob = np.mean(err_group)
        err_val = np.mean((1.-err_group)*err_group)
        if kk <= 0:
            print("error: get_system_error")
            continue
        acc_k = 1 - simple_group_err(err_prob, nn, kk, _var = err_val)
        # print(acc_k)
        ans = ans* acc_k
    return 1-ans
    
    
    pass