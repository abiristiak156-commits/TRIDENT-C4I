"""
Project: TRIDENT-C4I | Authors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.underwater_sonar import UnderwaterAcousticSystem
from modules.maritime_ops import MaritimeTracker

if __name__ == "__main__":
    sonar = UnderwaterAcousticSystem()
    tracker = MaritimeTracker()
    print("SONAR:", sonar.analyze_sonar_ping(50000, 50420))
    print("MODEM:", sonar.acoustic_modem_transmit(4.5))
    print("RADAR:", tracker.detect_dark_ship(24.5, False))
    print("SAR:", tracker.nearest_patrol([6, 9], [{"id": "Patrol-02", "xy": [4, 6], "knots": 34}]))
