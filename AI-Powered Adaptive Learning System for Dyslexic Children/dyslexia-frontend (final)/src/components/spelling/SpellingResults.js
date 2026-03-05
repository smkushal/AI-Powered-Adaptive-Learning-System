import React from 'react';
import { useNavigate } from 'react-router-dom';
import './SpellingResults.css';

const SpellingResults = ({ results, onContinue, onExit, mode }) => {
  const navigate = useNavigate();

  const total = results.total_questions || 5;
  const correct = results.correct_answers || 0;
  const accuracy = total > 0 ? Math.round((correct / total) * 100) : 0;
  const points = results.points_earned || 0;
  const streak = results.best_streak || 0;

  const getPerformanceMessage = (accuracy) => {
    if (accuracy >= 85) return "🏆 Outstanding spelling! You're a champion!";
    if (accuracy >= 70) return "🌟 Excellent work! Keep shining!";
    if (accuracy >= 55) return "👍 Good progress! You're improving!";
    return "💪 Keep practicing — you'll master it!";
  };

  const getModeTitle = () => {
    return mode === 'missing_letters' ? 'Missing Letters' : 'Complete Words';
  };

  const getGrade = (accuracy) => {
    if (accuracy >= 90) return { grade: 'A+', color: '#4CAF50' };
    if (accuracy >= 80) return { grade: 'A', color: '#4CAF50' };
    if (accuracy >= 70) return { grade: 'B', color: '#FF9800' };
    if (accuracy >= 60) return { grade: 'C', color: '#FF9800' };
    if (accuracy >= 50) return { grade: 'D', color: '#F44336' };
    return { grade: 'F', color: '#F44336' };
  };

  const grade = getGrade(accuracy);

  // ✅ PROFESSIONAL PRINT HANDLER
  const handlePrintReport = () => {
    document.body.classList.add('printing');
    window.print();
    setTimeout(() => {
      document.body.classList.remove('printing');
    }, 100);
  };

  return (
    <div className="spelling-results fade-in">
      <div className="results-card card">

        <div className="results-header">
          <h1>📝 {getModeTitle()} Complete!</h1>
          <p>{getPerformanceMessage(accuracy)}</p>
          <span className="total-questions-badge">
            {total} Words Completed
          </span>
        </div>

        <div className="results-stats">
          <div className="stat-card">
            <div className="stat-icon">✅</div>
            <div className="stat-value">{correct}/{total}</div>
            <div className="stat-label">Correct</div>
          </div>

          <div className="stat-card">
            <div className="stat-icon">📊</div>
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
          <h3>📚 Spelling Insights</h3>
          <p>
            {accuracy >= 70 
              ? "🎯 Excellent! You're ready for harder words!" 
              : "🌱 Focus on letter sounds and syllable breaks"}
          </p>
          <p>
            {streak >= 3 
              ? `🔥 Amazing ${streak}-word streak!` 
              : "💪 Try to build a longer streak next time"}
          </p>
          <p className="summary-stats">
            {correct}/{total} correct • {points} points earned
          </p>
        </div>

        {/* NO-PRINT BUTTONS */}
        <div className="results-actions no-print">
          <button onClick={onContinue} className="btn btn-success">
            Continue {getModeTitle()} (Next 5 Words 🚀)
          </button>
          <button onClick={handlePrintReport} className="btn btn-secondary">
            🖨️ Print Report
          </button>
          <button onClick={onExit} className="btn">
            ← Back to Modules
          </button>
        </div>

        {/* PRINT-ONLY FOOTER */}
        <div className="print-only">
          <div className="print-date">
            Report generated: {new Date().toLocaleDateString('en-US', { 
              year: 'numeric', 
              month: 'long', 
              day: 'numeric' 
            })}
          </div>
          <div className="print-footer">
            Dyslexia Adaptive Learning System • Spelling Report
          </div>
        </div>

        {/* ENCOURAGEMENT - HIDDEN IN PRINT */}
        <div className="encouragement no-print">
          <p>🎉 Every word you learn makes you smarter — keep going!</p>
        </div>

      </div>
    </div>
  );
};

export default SpellingResults;