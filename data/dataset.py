import numpy as np

def make_branch_trace(pattern_type, length):
    if pattern_type == 'strongly_taken':
        return np.random.choice([0,1], size=length, p=[0.1, 0.9])

    elif pattern_type == 'alternating':
        return np.array([i % 2 for i in range(length)])

    elif pattern_type == 'periodic_k':
        k = np.random.choice([3,4,5,7])
        return np.array([1 if i % k != 0 else 0 for i in range(length)])

    elif pattern_type == 'random':
        return np.random.randint(0, 2, size=length)

    else:  # real_like
        trace = [np.random.randint(0,2)]
        for _ in range(length-1):
            trace.append(trace[-1] if np.random.random() < 0.75 else 1-trace[-1])
        return np.array(trace)

def generate_trace(N_BRANCHES=20, SEQ_LEN=500):
    patterns = ['strongly_taken','alternating','periodic_k','random','real_like']
    full_trace = []

    for i in range(N_BRANCHES):
        p = patterns[i % len(patterns)]
        full_trace.extend(make_branch_trace(p, SEQ_LEN))

    return np.array(full_trace)