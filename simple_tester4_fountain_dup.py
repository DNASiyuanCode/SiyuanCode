import tests.testof_fountain
# tests.testof_fountain.testof_fountain2_analysis(72000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(80000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(90000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(100000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(101000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102100,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102200,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102300,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102400,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102500,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102600,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102700,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102800,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(102900,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(103000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(104000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(105000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(106000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(107000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(108000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(109000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(110000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(120000,duplicate=10.)
# tests.testof_fountain.testof_fountain2_analysis(130000,duplicate=10.)


# dup = 5., 445
for f_want in [1e-9, 1e-7, 1e-5, 1e-3, .1, .3, .5, .7, .9]:
    l = 100000
    r = 110000
    while l < r-1:
        m = (l+r)//2
        __res = tests.testof_fountain.testof_fountain2_analysis(
            m, duplicate=5.)
        if __res > f_want:
            l = m
        else:
            r = m
    print("res", r)
    print()
