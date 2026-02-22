import matplotlib.pyplot as plt

def chemical_rector(A,B,C,K1, K2, end_time, dt):
    time= 0
    substance_A =[]
    substance_B =[]
    substance_C =[]
    time_points =[]
    while time <= end_time:
        substance_A = []
        substance_B = []
        substance_C = []
        time_points = []
        time_points.append(time)
        time += dt
        val = K2*C -K1 *A *B
        A += val * dt
        B += val * dt
        C += (2 * K1 * A * B - 2 * K2 * C) *dt
        substance_A.append(A)
        substance_B.append(B)
        substance_C.append(C)
        plt.clf()
        plt.title("Simulation of a Chemical Reactor")
        plt.xlabel("Time (s)")
        plt.ylabel("Quantity (gm)")
        plt.xlim(0, end_time)
        plt.plot(time_points, substance_A, label = "Substance A")
        plt.plot(time_points, substance_B, label = "Substance B")
        plt.plot(time_points, substance_C, label = "Substance C")
        plt.legend()
        plt.grid()
        plt.pause(0.001)
    plt.show()

    def main():
        chemical_rector(100,50, 0, 0.008, 0.002, 10, 0.1)

    if __name__== "__main__":
        main()