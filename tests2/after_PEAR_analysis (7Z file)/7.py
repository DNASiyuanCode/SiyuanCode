# Compare in-vitro and in-silico error rate
# 分析模拟和实际的错误率
import json
import numpy as np
import pandas
import teacoder.simulator as sim

c = pandas.read_csv("tests/scratch/C077V805G0 refer 分析.csv")
f1 = open("tests/scratch/samples37z.json", "r")
strands = json.load(f1)

# print(c)
ref_id = np.array(c["RefID"].to_numpy(), dtype=np.int32)
position = np.array(c["Position"].to_numpy(), dtype=np.int32)
coverage = np.array(c["Coverage"].to_numpy(), dtype=np.int32)
cov_ins = np.array(c["InsNo"].to_numpy(), dtype=np.int32)
cov_del = np.array(c["DelNo"].to_numpy(), dtype=np.int32)
cov_mut = np.array(c["MutNo"].to_numpy(), dtype=np.int32)
err_rate = ((cov_mut+cov_del+cov_ins+1e-20) / (coverage+1e-20))
# print(err_rate)


np.where(coverage == 0)
# print(np.min(coverage))

# print(ref_id)
# print(position)
# print(coverage)

start_pos = [0]
end_pos = []
for i in range(ref_id.shape[0]-1):
    if (ref_id[i]!=ref_id[i+1]):
        start_pos.append(i+1)

end_pos = list(start_pos[1:])
end_pos.append(ref_id.shape[0])
start_pos = np.array(start_pos, dtype=np.int32)
end_pos = np.array(end_pos, dtype=np.int32)
# print(start_pos)
# print(end_pos)

for i in range(start_pos.shape[0]):
    # print(ref_id[start_pos[i]:end_pos[i]])
    # print(np.cumprod(1-err_rate[start_pos[i]:end_pos[i]]))
    cumerr = 1 - np.cumprod(1-err_rate[start_pos[i]:end_pos[i]])[-1]
    avgcovrg = np.mean(coverage[start_pos[i]:end_pos[i]])
    all_err = cumerr ** avgcovrg
    cumerr2 = 1 - np.cumprod(1-err_rate[start_pos[i]:end_pos[i]] ** coverage[start_pos[i]:end_pos[i]])[-1]
    # print(strands[i])
    err_ = 1-sim.overall.calculate_acc_list(strands[i])[0]
    print("%.9f,%.9f,%.9f" % (err_, cumerr, all_err))
    pass
