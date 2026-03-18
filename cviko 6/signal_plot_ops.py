import matplotlib.pyplot as plt
def load_signal_from_txt(path):

    with open(path, mode = "r") as ekg_signal:
        values = []

        for line in ekg_signal:
            line = line.strip()
            if line:
                values.append(float(line))

    return values

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    return sum(values)/len(values)








