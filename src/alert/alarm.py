import time
import sys
import platform
from utils.config import ALERT_LEVEL_1_THRESHOLD, ALERT_LEVEL_2_THRESHOLD, ALERT_LEVEL_3_THRESHOLD

# Platform-specific alarm handling
if platform.system() == 'Windows':
    import winsound

class AlarmSystem:
    def __init__(self):
        self.last_alarm_time = 0
        self.alarm_level = 0

    def trigger_alarm(self, attention_score):
        current_time = time.time()
        level = 0
        if attention_score <= ALERT_LEVEL_3_THRESHOLD:
            level = 3
        elif attention_score <= ALERT_LEVEL_2_THRESHOLD:
            level = 2
        elif attention_score <= ALERT_LEVEL_1_THRESHOLD:
            level = 1

        if level > self.alarm_level or (current_time - self.last_alarm_time) > 5:  # Reset after 5 seconds
            self.alarm_level = level
            self.last_alarm_time = current_time
            self._sound_alarm(level)

    def _sound_alarm(self, level):
        """Trigger audible alarm with platform-specific sound"""
        if level == 1:
            print("WARNING: Attention low!")
            self._beep(frequency=1000, duration=200)  # Single beep
        elif level == 2:
            print("ALERT: Drowsiness Detected!")
            self._beep(frequency=1500, duration=300)  # Medium beep
        elif level == 3:
            print("CRITICAL: Severe Drowsiness!")
            # Triple beep pattern
            for _ in range(3):
                self._beep(frequency=2000, duration=200)
                time.sleep(0.15)

    def _beep(self, frequency=1500, duration=300):
        """Cross-platform beep using winsound on Windows"""
        try:
            if platform.system() == 'Windows':
                winsound.Beep(frequency, duration)
            else:
                # Fallback for non-Windows systems
                print(f"\a")  # System bell
        except Exception as e:
            print(f"Error playing alarm sound: {e}")

# For backward compatibility
def trigger_alarm():
    print("ALERT: Drowsiness Detected!")
    try:
        if platform.system() == 'Windows':
            import winsound
            winsound.Beep(1500, 300)
        else:
            print(f"\a")
    except Exception as e:
        print(f"Error: {e}")