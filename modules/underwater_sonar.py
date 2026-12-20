"""
Project: TRIDENT-C4I (AI-Driven Maritime C2 Framework)
Modules 2 & 4: Underwater SONAR Threat Detection & Acoustic Modem Channel Simulator
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import numpy as np

class UnderwaterAcousticSystem:
    def __init__(self, depth_m=120.0, salinity_ppt=35.0, temp_c=24.0):
        self.sound_speed = (
            1448.96 + 4.591 * temp_c - 5.304e-2 * (temp_c**2)
            + 1.340 * (salinity_ppt - 35.0) + 1.630e-2 * depth_m
        )

    def analyze_sonar_ping(self, echo_freq_hz, target_doppler_hz):
        velocity_knots = ((target_doppler_hz - echo_freq_hz) / echo_freq_hz) * self.sound_speed * 1.94384
        if abs(velocity_knots) > 4.0:
            return {
                "target": "SUBSURFACE UUV / SUBMARINE DETECTED",
                "speed_knots": round(abs(velocity_knots), 2),
                "sound_speed_ms": round(self.sound_speed, 2)
            }
        return {"target": "MARINE LIFE / AMBIENT NOISE", "speed_knots": 0.0, "sound_speed_ms": round(self.sound_speed, 2)}

    def acoustic_modem_transmit(self, distance_km, freq_khz=15.0):
        f2 = freq_khz ** 2
        alpha_db_km = (0.11 * f2 / (1 + f2)) + (44 * f2 / (4100 + f2)) + (2.75e-4 * f2) + 0.003
        total_loss_db = 20 * np.log10(distance_km * 1000) + (alpha_db_km * distance_km)
        snr_db = round(185.0 - total_loss_db, 2)
        return {"link_status": "VERIFIED ACOUSTIC LINK" if snr_db > 10 else "WEAK SIGNAL", "snr_db": snr_db}

if __name__ == "__main__":
    sonar = UnderwaterAcousticSystem()
    print(sonar.analyze_sonar_ping(50000, 50420))
    print(sonar.acoustic_modem_transmit(distance_km=4.5))
