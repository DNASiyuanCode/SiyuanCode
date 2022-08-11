import numpy as np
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