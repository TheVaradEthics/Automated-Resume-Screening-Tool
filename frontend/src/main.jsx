import React, { useEffect, useMemo, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Upload, FileText, Users, CheckCircle2, XCircle, Download, RefreshCw, Server } from 'lucide-react';
import './styles.css';

const API_BASE = 'http://127.0.0.1:8000';

function MetricCard({ title, value, icon, tone }) {
  return (
    <div className={`metric-card ${tone || ''}`}>
      <div>
        <p>{title}</p>
        <h2>{value}</h2>
      </div>
      <div className="metric-icon">{icon}</div>
    </div>
  );
}

function ScoreBar({ value }) {
  return (
    <div className="score-wrap">
      <div className="score-label">{Number(value).toFixed(2)}%</div>
      <div className="score-track">
        <div className="score-fill" style={{ width: `${Math.min(100, Math.max(0, value))}%` }} />
      </div>
    </div>
  );
}

function App() {
  const [backendStatus, setBackendStatus] = useState('Checking...');
  const [jobDescription, setJobDescription] = useState('');
  const [requiredSkills, setRequiredSkills] = useState('');
  const [minScore, setMinScore] = useState(60);
  const [files, setFiles] = useState([]);
  const [useSamples, setUseSamples] = useState(true);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState([]);
  const [summary, setSummary] = useState(null);
  const [error, setError] = useState('');

  async function checkBackend() {
    try {
      const res = await fetch(`${API_BASE}/health`);
      const data = await res.json();
      setBackendStatus(data.status === 'healthy' ? 'Connected' : 'Unknown');
    } catch (err) {
      setBackendStatus('Disconnected');
    }
  }

  async function loadDefaultJob() {
    try {
      const res = await fetch(`${API_BASE}/api/default-job`);
      const data = await res.json();
      setJobDescription(data.job_description);
      setRequiredSkills(data.required_skills);
      setMinScore(data.min_score);
    } catch (err) {
      setError('Unable to load default job. Start the backend first.');
    }
  }

  useEffect(() => {
    checkBackend();
    loadDefaultJob();
  }, []);

  const shortlisted = useMemo(() => results.filter((r) => r.decision === 'Shortlisted').length, [results]);
  const rejected = useMemo(() => results.filter((r) => r.decision === 'Rejected').length, [results]);

  function handleFiles(event) {
    setFiles(Array.from(event.target.files || []));
  }

  async function analyze() {
    setLoading(true);
    setError('');
    setResults([]);
    setSummary(null);

    try {
      const formData = new FormData();
      formData.append('job_description', jobDescription);
      formData.append('required_skills', requiredSkills);
      formData.append('min_score', String(minScore));
      formData.append('use_samples', String(useSamples));
      files.forEach((file) => formData.append('files', file));

      const res = await fetch(`${API_BASE}/api/analyze`, {
        method: 'POST',
        body: formData,
      });

      if (!res.ok) {
        const data = await res.json().catch(() => ({}));
        throw new Error(data.detail || 'Analysis failed.');
      }

      const data = await res.json();
      setSummary(data);
      setResults(data.results || []);
    } catch (err) {
      setError(err.message || 'Something went wrong.');
    } finally {
      setLoading(false);
    }
  }

  function downloadReport() {
    window.open(`${API_BASE}/api/download-report`, '_blank');
  }

  return (
    <main className="app-shell">
      <section className="hero">
        <div>
          <div className="badge"><FileText size={16} /> Python + NLP + ML Project</div>
          <h1>Automated Resume Screening Tool</h1>
          <p>
            Upload resumes, compare them with a job description, calculate matching scores,
            rank candidates, and export a professional CSV report.
          </p>
        </div>
        <div className={`status-card ${backendStatus.toLowerCase()}`}>
          <Server size={24} />
          <span>Backend</span>
          <strong>{backendStatus}</strong>
          <button onClick={checkBackend}><RefreshCw size={15} /> Refresh</button>
        </div>
      </section>

      <section className="grid-layout">
        <div className="panel form-panel">
          <div className="panel-heading">
            <h2>Job Requirement</h2>
            <button className="secondary" onClick={loadDefaultJob}>Load Demo JD</button>
          </div>

          <label>Job Description</label>
          <textarea
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            rows="8"
            placeholder="Paste the job description here..."
          />

          <label>Required Skills</label>
          <input
            value={requiredSkills}
            onChange={(e) => setRequiredSkills(e.target.value)}
            placeholder="python, sql, pandas, power bi"
          />

          <div className="two-col">
            <div>
              <label>Shortlist Minimum Score</label>
              <input
                type="number"
                min="0"
                max="100"
                value={minScore}
                onChange={(e) => setMinScore(Number(e.target.value))}
              />
            </div>
            <div className="sample-toggle">
              <label>Sample Data</label>
              <button className={useSamples ? 'toggle active' : 'toggle'} onClick={() => setUseSamples(!useSamples)}>
                {useSamples ? 'Using Samples' : 'Samples Off'}
              </button>
            </div>
          </div>
        </div>

        <div className="panel upload-panel">
          <h2>Resume Upload</h2>
          <p>Supported formats: PDF, DOCX, TXT. You can also use the built-in sample resumes.</p>

          <label className="upload-box">
            <Upload size={34} />
            <strong>Select Resume Files</strong>
            <span>{files.length ? `${files.length} file(s) selected` : 'Click to browse files'}</span>
            <input type="file" multiple accept=".pdf,.docx,.txt" onChange={handleFiles} />
          </label>

          {files.length > 0 && (
            <div className="file-list">
              {files.map((file, index) => <span key={index}>{file.name}</span>)}
            </div>
          )}

          <button className="primary" onClick={analyze} disabled={loading || !jobDescription.trim()}>
            {loading ? 'Analyzing Resumes...' : 'Analyze & Rank Resumes'}
          </button>

          {error && <div className="error-box">{error}</div>}
        </div>
      </section>

      <section className="metrics">
        <MetricCard title="Total Resumes" value={summary?.total_resumes || results.length || 0} icon={<Users />} />
        <MetricCard title="Shortlisted" value={summary?.shortlisted_count ?? shortlisted} icon={<CheckCircle2 />} tone="success" />
        <MetricCard title="Rejected" value={summary?.rejected_count ?? rejected} icon={<XCircle />} tone="danger" />
        <MetricCard title="CSV Report" value={summary ? 'Ready' : 'Pending'} icon={<Download />} />
      </section>

      <section className="panel results-panel">
        <div className="panel-heading">
          <div>
            <h2>Candidate Ranking</h2>
            <p>Scores combine job-description similarity, required skills, and experience signals.</p>
          </div>
          <button className="secondary" onClick={downloadReport} disabled={!summary}>
            <Download size={16} /> Download CSV
          </button>
        </div>

        {results.length === 0 ? (
          <div className="empty-state">
            <FileText size={48} />
            <h3>No results yet</h3>
            <p>Run the analysis to see ranked candidates here.</p>
          </div>
        ) : (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Rank</th>
                  <th>Candidate</th>
                  <th>Score</th>
                  <th>Matched Skills</th>
                  <th>Missing Skills</th>
                  <th>Experience</th>
                  <th>Decision</th>
                </tr>
              </thead>
              <tbody>
                {results.map((row) => (
                  <tr key={`${row.rank}-${row.file_name}`}>
                    <td>#{row.rank}</td>
                    <td>
                      <strong>{row.candidate_name}</strong>
                      <small>{row.file_name}</small>
                    </td>
                    <td><ScoreBar value={row.score} /></td>
                    <td>{row.matched_skills}</td>
                    <td>{row.missing_skills}</td>
                    <td>{row.experience_years} yrs</td>
                    <td><span className={row.decision === 'Shortlisted' ? 'pill ok' : 'pill no'}>{row.decision}</span></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </main>
  );
}

createRoot(document.getElementById('root')).render(<App />);
