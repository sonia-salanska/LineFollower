import time
import matplotlib.pyplot as plt
from src.control.pid import PIDController


def run_simulation() -> None:
    # Inicjalizacja PID z przykładowymi wzmocnieniami dla robota 1.5-2kg
    pid = PIDController(
        kp=1.2,
        ki=0.01,
        kd=0.15,
        min_out=-50.0,
        max_out=50.0,
        integral_limit=30.0
    )

    dt = 0.05  # 50 ms interwał pętli
    # Przykładowy scenariusz: uchyb rośnie do 45 px i wraca
    errors = [0, 5, 15, 30, 45, 40, 25, 10, 2, 0, -5, -15, -10, 0]

    outputs = []
    integrals = []

    print("=== SYMULACJA PID ===")
    for step, err in enumerate(errors):
        correction = pid.compute(err, dt)
        outputs.append(correction)
        integrals.append(pid._integral)
        print(f"Krok {step:2d} | Uchyb: {err:+3.0f} px -> Korekta PWM: {correction:+6.2f}")

    # Rysowanie wykresu
    plt.figure(figsize=(10, 5))
    plt.plot(errors, label="Uchyb (Error) [px]", marker='o')
    plt.plot(outputs, label="Korekta PID (Output)", marker='s')
    plt.plot(integrals, label="Stan całki (Integral)", marker='^')
    plt.title("Symulacja regulatora PID dla Line Followera")
    plt.xlabel("Krok pętli")
    plt.ylabel("Wartość")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    run_simulation()