class StressAnalyzer:
    def __init__(self):
        self.stress_threshold = 0.7
        self.stress_history = {}
    
    def analyze_stress(self, user_id, pulse_data, facial_data=None):
        """
        Analyze stress level based on pulse data and facial expressions
        For now, we'll simulate this since we don't have real IoT data
        """
        # Simulate stress analysis - in real implementation, this would use ML models
        import random
        
        # Base stress level (simulated)
        base_stress = random.uniform(0.1, 1.0)
        
        # Adjust based on recent performance (simulated)
        performance_factor = self.stress_history.get(user_id, 0.5)
        stress_level = max(0.1, min(1.0, base_stress - (0.3 * performance_factor)))
        
        # Store for next analysis
        self.stress_history[user_id] = stress_level
        
        return {
            'stress_level': stress_level,
            'is_high_stress': stress_level > self.stress_threshold,
            'recommendation': 'easier_questions' if stress_level > self.stress_threshold else 'continue_current'
        }
    
    def update_performance(self, user_id, is_correct, response_time):
        """Update stress history based on performance"""
        performance_score = 1.0 if is_correct else 0.3
        time_factor = min(1.0, response_time / 30.0)  # Normalize response time
        
        current_performance = self.stress_history.get(user_id, 0.5)
        new_performance = (current_performance * 0.7) + (performance_score * time_factor * 0.3)
        self.stress_history[user_id] = new_performance

# Global stress analyzer instance
stress_analyzer = StressAnalyzer()
