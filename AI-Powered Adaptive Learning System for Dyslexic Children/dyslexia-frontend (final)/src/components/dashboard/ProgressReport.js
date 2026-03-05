import React, { useState, useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { useUser } from '../../contexts/UserContext';
import './ProgressReport.css';
import html2pdf from "html2pdf.js";

const ProgressReport = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const { currentUser } = useUser();
  const [reportData, setReportData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadReportData = async () => {
      try {
        if (location.state?.results) {
          setReportData({
            module: location.state.module,
            mode: location.state.mode,
            isCurrentSession: true,
            timestamp: new Date().toISOString(),
            ...(location.state.results.report || location.state.results)
          });
        } else {
          const storedProgress = JSON.parse(
            localStorage.getItem("dyslexia_userProgress") || "{}"
          );

          setReportData({
            isCurrentSession: false,
            userProgress: storedProgress,
            overallProgress: calculateOverallProgress(storedProgress)
          });
        }
      } catch (error) {
        console.error('Error loading report:', error);
      } finally {
        setLoading(false);
      }
    };

    loadReportData();
  }, [location]);

  const getGrade = (accuracy) => {
    if (accuracy >= 90) return { grade: 'A+', color: '#4CAF50' };
    if (accuracy >= 80) return { grade: 'A', color: '#4CAF50' };
    if (accuracy >= 70) return { grade: 'B', color: '#FF9800' };
    if (accuracy >= 60) return { grade: 'C', color: '#FF9800' };
    if (accuracy >= 50) return { grade: 'D', color: '#F44336' };
    return { grade: 'F', color: '#999' };
  };

  const generateSuggestions = (modules) => {
    const suggestions = [];
    if (!modules) return ["Complete modules to receive suggestions"];

    Object.keys(modules).forEach(module => {
      const m = modules[module];
      if (!m || !m.attempted) {
        suggestions.push(`Try starting the ${module.toUpperCase()} module`);
        return;
      }

      if (m.averageAccuracy >= 85) {
        suggestions.push(`Great performance in ${module.toUpperCase()} — keep it up!`);
      } else if (m.averageAccuracy >= 60) {
        suggestions.push(`Good progress in ${module.toUpperCase()}, practice more`);
      } else {
        suggestions.push(`Focus more on ${module.toUpperCase()} — needs improvement`);
      }
    });

    return suggestions;
  };

  const calculateOverallProgress = (progress = {}) => {
    const modules = ['math', 'spelling', 'reading'];
    let totalPoints = 0;
    let totalAccuracy = 0;
    let attemptedCount = 0;
    const normalized = {};

    modules.forEach(module => {
      const data = progress[module];

      if (!data || data.sessionsCompleted === 0) {
        normalized[module] = {
          reportsCount: 0,
          totalPoints: 0,
          averageAccuracy: 0,
          attempted: false
        };
        return;
      }

      const points = data.totalPoints || 0;
      const accuracy = data.averageAccuracy || 0;
      const reportsCount = data.sessionsCompleted || 1;

      normalized[module] = {
        reportsCount,
        totalPoints: points,
        averageAccuracy: accuracy,
        attempted: true
      };

      totalPoints += points;
      totalAccuracy += accuracy;
      attemptedCount++;
    });

    const finalAccuracy = attemptedCount
      ? Math.round(totalAccuracy / attemptedCount)
      : 0;

    return {
      normalizedModules: normalized,
      totalPoints,
      averageAccuracy: finalAccuracy,
      grade: getGrade(finalAccuracy).grade
    };
  };

  const getModuleIcon = (module) => {
    if (module === 'math') return '🔢';
    if (module === 'spelling') return '📝';
    if (module === 'reading') return '📖';
    return '🎯';
  };

  const formatDate = (dateString) =>
    new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });

  const handlePrint = () => {
    const content = document.getElementById("print-area");
    if (!content) return alert("Print area not found");

    const clone = content.cloneNode(true);
    clone.querySelectorAll(".report-actions").forEach(el => el.remove());

    const printWindow = window.open("", "_blank", "width=900,height=650");

    printWindow.document.write(`
      <html>
        <head>
          <title>Progress Report</title>
          <style>
            body { font-family: Arial; padding: 20px; color: black; }
            h1,h2,h3,p,li,span { color: black !important; }
            .card { border:1px solid #ccc; padding:15px; margin-bottom:12px; border-radius:8px; }
          </style>
        </head>
        <body>${clone.innerHTML}</body>
      </html>
    `);

    printWindow.document.close();
    printWindow.onload = () => {
      printWindow.print();
      printWindow.close();
    };
  };

  const downloadCertificatePDF = () => {
    const element = document.getElementById("certificate");
    if (!element) return alert("Certificate not found");

    html2pdf().set({
      margin: 0,
      filename: "Dyslexia_Certificate.pdf",
      image: { type: "jpeg", quality: 1 },
      html2canvas: { scale: 3 },
      jsPDF: { unit: "mm", format: "a4", orientation: "portrait" }
    }).from(element).save();
  };

  if (loading) {
    return (
      <div className="progress-report loading">
        <div className="loading-spinner">📊</div>
        <h2>Loading Your Progress Report...</h2>
      </div>
    );
  }

  if (reportData?.isCurrentSession) {
    const accuracy = reportData.accuracy || 0;
    const grade = getGrade(accuracy);

    return (
      <div className="progress-report" id="print-area">
        <div className="report-header card">
          <h1>📊 Session Report</h1>
          <div className="student-info">
            <div><strong>Student:</strong> {currentUser?.name}</div>
            <div><strong>Age:</strong> {currentUser?.age}</div>
            <div><strong>Date:</strong> {formatDate(reportData.timestamp)}</div>
          </div>
        </div>

        <div className="module-performance card">
          <h2>{reportData.module?.toUpperCase()}</h2>

          <div className="performance-grid">
            <div className="performance-card main-score">
              <div className="score-grade">{grade.grade}</div>
              <div className="score-value">{accuracy}%</div>
            </div>

            <div className="performance-card">
              Correct: {reportData.correct_answers || reportData.correct_pronunciations || 0}
            </div>

            <div className="performance-card">
              Points: {reportData.points_earned || 0}
            </div>
          </div>
        </div>

        <div className="report-actions">
          <button onClick={() => navigate('/modules')} className="btn btn-success">Continue</button>
          <button onClick={handlePrint} className="btn">📄 Print</button>
        </div>
      </div>
    );
  }

  const { overallProgress } = reportData || {};
  const modules = overallProgress?.normalizedModules || {};

  return (
    <div className="progress-report" id="print-area">
      <div className="report-header card">
        <h1>📊 Master Learning Report</h1>
        <div className="student-info">
          <div><strong>Student:</strong> {currentUser?.name}</div>
          <div><strong>Age:</strong> {currentUser?.age}</div>
          <div><strong>Generated:</strong> {formatDate(new Date())}</div>
        </div>
      </div>

      <div className="overall-progress card">
        <h2>📈 Overall Performance</h2>
        <p>Total Points: {overallProgress?.totalPoints || 0}</p>
        <p>Accuracy: {overallProgress?.averageAccuracy || 0}%</p>
        <p>Grade: {overallProgress?.grade || "—"}</p>
      </div>

      <div className="module-progress-section">
        <h2>📚 Module Summary</h2>

        {['math', 'spelling', 'reading'].map(module => {
          const progress = modules[module] || {};
          const grade = getGrade(progress.averageAccuracy || 0);

          return (
            <div key={module} className="module-progress-card card">
              <h3>{getModuleIcon(module)} {module.toUpperCase()}</h3>
              {progress.attempted ? (
                <>
                  <p>Reports: {progress.reportsCount}</p>
                  <p>Total Points: {progress.totalPoints}</p>
                  <p>Accuracy: {progress.averageAccuracy}%</p>
                  <p>Grade: <strong style={{ color: grade.color }}>{grade.grade}</strong></p>
                </>
              ) : (
                <p>⚠️ Not Attempted Yet</p>
              )}
            </div>
          );
        })}
      </div>

      <div className="overall-progress card">
        <h2>🧠 Suggestions to Improve</h2>
        <ul>
          {generateSuggestions(modules).map((tip, i) => (
            <li key={i}>👉 {tip}</li>
          ))}
        </ul>
      </div>

      {/* 🎓 PROFESSIONAL CERTIFICATE (A4 FIXED) */}
      {/* 🎓 FULL PAGE CERTIFICATE */}
<div id="certificate" className="certificate-page">
  <div className="certificate-border">

    <h1 className="cert-title">Certificate of Achievement</h1>

    <p className="cert-text">This certificate is proudly awarded to</p>

    <h2 className="cert-name">{currentUser?.name}</h2>

    <p className="cert-text">
      for successfully completing the  
      <strong> Dyslexia Adaptive Learning Program</strong>  
      with excellence and dedication.
    </p>

    <h3 className="cert-grade">
      Grade Awarded: <strong>{overallProgress?.grade || "A+"}</strong>
    </h3>

    <p className="cert-text">
      Date Issued: {new Date().toLocaleDateString()}
    </p>

    <div className="cert-signatures">
      <div>Program Director</div>
      <div>Institution Seal</div>
      <div>Principal</div>
    </div>

    <p className="cert-id">
      Certificate ID: DAL-{Math.floor(Math.random() * 999999)}
    </p>

  </div>
</div>


      <div className="report-actions no-print">
        <button onClick={() => navigate('/modules')} className="btn btn-success">Continue Learning</button>
        <button onClick={handlePrint} className="btn">📄 Print Report</button>
        <button onClick={downloadCertificatePDF} className="btn btn-success">🎓 Download Certificate</button>
      </div>
    </div>
  );
};

export default ProgressReport;
