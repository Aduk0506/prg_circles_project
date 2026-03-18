import math

def radius_sum(r1, r2):

    return r1 + r2

def euclid_distance(x1, y1, x2, y2):
    ed = ((x2 - x1)**2 + (y2 - y1)**2)**0.5

    return ed

def has_intersection(circle_1, circle_2):
    d = euclid_distance(circle_1["x"], circle_1["y"], circle_2["x"], circle_2["y"])
    rs = radius_sum(circle_1["r"], circle_2["r"])
    rdiff = abs(circle_1["r"] - circle_2["r"])


    if d 
if __name__ == "__main__":
    print(radius_sum(2, 3))
    print(euclid_distance(0, 0, 3, 0))




