import time
import numpy as np
from src.utils.config import RobotConfig
from src.hardware.camera_adapter import PiCamera2Adapter
from src.control.vision import NumPyLineDetector


def main() -> None:
    config = RobotConfig.from_json("config.json")

    camera = PiCamera2Adapter(
        width=config.hardware.camera_width,
        height=config.hardware.camera_height
    )
    detector = NumPyLineDetector(threshold_value=config.control.threshold_value)

    print("=== TEST DETEKCJI LINII I KAMERY ===")
    print(f"Rozdzielczość: {config.hardware.camera_width}x{config.hardware.camera_height}")
    print(f"Aktualny próg (threshold): {detector.threshold_value}")
    print("Umieść robota nad linią. Naciśnij Ctrl+C, aby przerwać test.\n")

    camera.start()
    time.sleep(1.0)

    try:
        while True:
            frame = camera.read_frame()
            if frame is None:
                print("[OSTRZEŻENIE] Otrzymano pustą klatkę z kamery!")
                time.sleep(0.2)
                continue

            h, w, _ = frame.shape
            roi = frame[int(h * 0.6) : int(h * 0.8), 0:w]
            gray = np.mean(roi[:, :, :3], axis=2)
            min_val = float(np.min(gray))
            max_val = float(np.max(gray))
            black_pixels = int(np.sum(gray < detector.threshold_value))

            error = detector.compute_line_error(frame)

            if error is not None:
                side = "ŚRODEK"
                if error < -15:
                    side = "LEWO <<<"
                elif error > 15:
                    side = "PRAWO >>>"

                print(
                    f"[WIDZĘ LINIĘ] Uchyb: {error:+7.1f} px ({side:9s}) | "
                    f"Czarne piksele: {black_pixels:4d} | "
                    f"Jasność min/max: {min_val:5.1f} / {max_val:5.1f}"
                )
            else:
                print(
                    f"[BRAK LINII ] Nie wykryto linii poniżej progu {detector.threshold_value} | "
                    f"Najciemniejszy punkt: {min_val:5.1f}"
                )

            time.sleep(0.15)

    except KeyboardInterrupt:
        print("\nZatrzymywanie testu...")
    finally:
        camera.stop()
        camera.release()
        print("Kamera zwolniona pomyślnie.")


if __name__ == "__main__":
    main()