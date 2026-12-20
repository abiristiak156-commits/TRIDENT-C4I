"""
Project: TRIDENT-C4I | Modules 3 & 9: Naval Radar & SAR Dispatch
Authors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
import math

class MaritimeTracker:
    def detect_dark_ship(self, knots, ais_on):
        return "INTRUSION ALERT: Dark Vessel!" if (not ais_on and knots > 18) else "NORMAL TRAFFIC"

    def nearest_patrol(self, target_xy, vessels):
        chosen = min(vessels, key=lambda v: math.dist(v["xy"], target_xy))
        mins = round((math.dist(chosen["xy"], target_xy) / chosen["knots"]) * 60, 1)
        return chosen["id"], mins
