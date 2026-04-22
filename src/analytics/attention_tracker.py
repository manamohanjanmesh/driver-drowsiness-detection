import time
from collections import deque

class AttentionTracker:
    def __init__(self, buffer_size=300):  # 5 minutes at 1 FPS, adjust as needed
        self.attention_history = deque(maxlen=buffer_size)
        self.start_time = time.time()
        self.drowsy_events = 0

    def update(self, attention_score, is_drowsy):
        self.attention_history.append(attention_score)
        if is_drowsy:
            self.drowsy_events += 1

    def get_average_attention(self):
        if not self.attention_history:
            return 100.0
        return sum(self.attention_history) / len(self.attention_history)

    def get_session_summary(self):
        total_time = time.time() - self.start_time
        avg_attention = self.get_average_attention()
        return {
            "total_drowsy_events": self.drowsy_events,
            "average_attention_score": round(avg_attention, 2),
            "session_duration_minutes": round(total_time / 60, 2)
        }