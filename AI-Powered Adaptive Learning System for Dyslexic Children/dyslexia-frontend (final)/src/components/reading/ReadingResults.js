import React from 'react';
import './ReadingResults.css';

const ReadingResults = ({ results, onContinue, onExit, mode }) => {

  const getPerformanceMessage = (accuracy) => {
    if (accuracy >= 85) return "🌟 Outstanding reading! You're a reading superstar!";
    if (accuracy >= 70) return "🎉 Excellent work! Your reading is improving!";
    if (accuracy >= 55) return "👍 Good progress! Keep going!";
    return "💪 Keep practicing — you're getting better!";
  };

  const getModeTitle = () => {
    switch (mode) {
      case 'words': return 'Word Reading';
      case 'sentences': return 'Sentence Reading';
      case 'paragraphs': return 'Paragraph Reading';
      default: return 'Reading Practice';
    }
  };

  const getModeIcon = () => {
    switch (mode) {
      case 'words': return '🔤';
      case 'sentences': return '📝';
      case 'paragraphs': return '📄';
      default: return '📖';
    }
  };

  const performance = results || {};

  const accuracy = performance.accuracy !== undefined
    ? performance.accuracy
    : Math.round((performance.correct_pronunciations / (performance.total_questions || 5)) * 100);

  return (
    <div className="reading-results report-page fade-in">
      <div className="results-card card">

        <div className="results-header">
          <h1>{getModeIcon()} {getModeTitle()} Complete!</h1>
          <p>{getPerformanceMessage(accuracy)}</p>
        </div>

        <div className="results-stats">

          <div className="stat-card">
            <div className="stat-icon">✅</div>
            <div className="stat-value">{performance.correct_pronunciations || 0}</div>
            <div className="stat-label">Correct Readings</div>
          </div>

          <div className="stat-card">
            <div className="stat-icon">📊</div>
            <div className="stat-value">{accuracy}%</div>
            <div className="stat-label">Accuracy</div>
          </div>

          <div className="stat-card">
            <div className="stat-icon">⭐</div>
            <div className="stat-value">{performance.points_earned || 0}</div>
            <div className="stat-label">Points Earned</div>
          </div>

          <div className="stat-card">
            <div className="stat-icon">🔥</div>
            <div className="stat-value">{performance.best_streak || performance.current_streak || 0}</div>
            <div className="stat-label">Best Streak</div>
          </div>

          <div className="stat-card main-grade">
            <div className="stat-icon">🏆</div>
            <div className="stat-value">{performance.grade || "—"}</div>
            <div className="stat-label">Grade</div>
          </div>

        </div>

        <div className="reading-achievements">
          <h3>🏅 Reading Achievements</h3>

          <div className="achievements-grid">

            <div className="achievement">
              <span className="achievement-icon">🎯</span>
              <div>
                <strong>Pronunciation Progress</strong>
                <p>Clearer and more confident reading</p>
              </div>
            </div>

            <div className="achievement">
              <span className="achievement-icon">🔥</span>
              <div>
                <strong>Streak Builder</strong>
                <p>Great consistency streak</p>
              </div>
            </div>

            <div className="achievement">
              <span className="achievement-icon">🚀</span>
              <div>
                <strong>Fluency Growth</strong>
                <p>Improved flow and expression</p>
              </div>
            </div>

          </div>
        </div>

        {performance.recommendations && (
          <div className="recommendations">
            <h3>📌 Improvement Tips</h3>
            <ul>
              {performance.recommendations.map((rec, index) => (
                <li key={index}>✓ {rec}</li>
              ))}
            </ul>
          </div>
        )}

        <div className="next-steps">
          <h3>📈 Next Steps</h3>
          <ul>
            <li>📖 Read aloud 15 minutes daily</li>
            <li>🎧 Listen & repeat difficult words</li>
            <li>🧠 Focus on meaning, not just speed</li>
            <li>❤️ Read topics you enjoy</li>
          </ul>
        </div>

        {/* ACTION BUTTONS */}
        <div className="results-actions">

          <button onClick={onContinue} className="btn btn-success">
            Continue {getModeTitle()} (Next 5)
          </button>

          <button onClick={() => window.print()} className="btn btn-secondary">
            🖨️ Print Report
          </button>

          <button onClick={onExit} className="btn">
            Try Different Mode 🏠
          </button>

        </div>

        <div className="encouragement">
          <p>📚 Reading opens doors to new worlds — keep exploring!</p>
        </div>

      </div>
    </div>
  );
};

export default ReadingResults;
