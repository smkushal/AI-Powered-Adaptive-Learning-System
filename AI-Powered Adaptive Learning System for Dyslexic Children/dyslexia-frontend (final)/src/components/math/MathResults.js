import React from 'react';
import { useNavigate } from 'react-router-dom';
import './MathResults.css';

const MathResults = ({ results, onContinue, onExit, isCheckpoint }) => {
  const navigate = useNavigate();

  const total = results.questions_answered || 0;
  const correct = results.correct_answers || 0;
  const accuracy = total > 0 ? Math.round((correct / total) * 100) : 0;
  const streak = results.best_streak || results.current_streak || 0;
  const points = results.points_earned || 0;

  const getGrade = (accuracy) => {
    if (accuracy >= 90) return { grade: 'A+', color: '#4CAF50' };
    if (accuracy >= 80) return { grade: 'A', color: '#4CAF50' };
    if (accuracy >= 70) return { grade: 'B', color: '#FF9800' };
    if (accuracy >= 60) return { grade: 'C', color: '#FF9800' };
    if (accuracy >= 50) return { grade: 'D', color: '#F44336' };
    return { grade: 'F', color: '#F44336' };
  };

  const getFunMessage = () => {
    if (accuracy >= 85) return "🌟 Amazing job! You're a Math Superstar!";
    if (accuracy >= 65) return "👏 Great work! Keep going, champion!";
    if (accuracy >= 40) return "💪 Good effort! Practice makes you stronger!";
    return "💖 It's okay! You're learning step by step — don't give up!";
  };

  const getStreakMessage = () => {
    if (streak >= 5) return "🔥 WOW! You're on a super streak!";
    if (streak >= 3) return "⭐ Nice streak! Keep it going!";
    return "🙂 Try building a longer streak next time!";
  };

  const grade = getGrade(accuracy);

  const handlePrintReport = () => {
    document.body.classList.add('printing');
    window.print();
    setTimeout(() => {
      document.body.classList.remove('printing');
    }, 100);
  };

  const handleBackToModules = () => {
    if (onExit) onExit();
    else navigate('/modules');
  };

  return (
    <div className="math-results fade-in">
      <div className="results-card card">
        <div className="results-header">
          <h1>📊 Math Session Complete!</h1>
          <p>{getFunMessage()}</p>
          <span className="total-questions-badge">
            {total} Questions Completed
          </span>
        </div>

        <div className="results-stats">
          <div className="stat-card">
            <div className="stat-icon">✅</div>
            <div className="stat-value">{correct}/{total}</div>
            <div className="stat-label">Correct</div>
          </div>

          <div className="stat-card">
            <div className="stat-icon">📈</div>
            <div className="stat-value">{accuracy}%</div>
            <div className="stat-label">Accuracy</div>
          </div>

          <div className="stat-card main-grade">
            <div className="stat-icon">🏆</div>
            <div className="stat-value">{grade.grade}</div>
            <div className="stat-label">Grade</div>
          </div>

          <div className="stat-card">
            <div className="stat-icon">⭐</div>
            <div className="stat-value">{points}</div>
            <div className="stat-label">Points</div>
          </div>

          <div className="stat-card">
            <div className="stat-icon">🔥</div>
            <div className="stat-value">{streak}</div>
            <div className="stat-label">Best Streak</div>
          </div>
        </div>

        <div className="recommendations">
          <h3>📝 Learning Insights</h3>
          <p>{getStreakMessage()}</p>
          <p>
            {accuracy >= 70 
              ? "🎯 Excellent progress! You're mastering math concepts!" 
              : "🌱 Keep practicing! Every question makes you stronger."}
          </p>
          <p>
              <p>
    {streak >= 3 
      ? `🔥 Amazing ${streak}-question streak!` 
      : "💪 Try to build a longer streak next time"}
  </p>
              <p className="summary-stats">
    {correct}/{total} correct • {points} points earned
  </p>
          </p>
        </div>

        <div className="results-actions no-print">
          {isCheckpoint && (
  <button onClick={onContinue} className="btn btn-success">
    Continue Math (Next 5 Questions)
  </button>
)}
          <button onClick={handleBackToModules} className="btn">
            ← Back to Modules
          </button>
          <button onClick={handlePrintReport} className="btn btn-secondary">
            🖨️ Print Report
          </button>
        </div>

        <div className="print-only">
          <div className="print-date">
            Report generated: {new Date().toLocaleDateString('en-US', { 
              year: 'numeric', 
              month: 'long', 
              day: 'numeric' 
            })}
          </div>
          <div className="print-footer">
            Dyslexia Adaptive Learning System • Personalized Learning Report
          </div>
        </div>
      </div>
    </div>
  );
};

export default MathResults;