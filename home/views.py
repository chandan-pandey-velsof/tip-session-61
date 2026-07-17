from django.http import HttpResponse


def index(request):
    return HttpResponse(HTML, content_type="text/html")


HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>TriangleIP Analytics Portal</title>
<link rel='stylesheet' href='/static/tip_design.css'/>
<script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
<script src="https://unpkg.com/htm@3/dist/htm.umd.js"></script>
<style>
.tip-tab-bar{display:flex;gap:0;border-bottom:2px solid var(--tip-border,#e2e8f0);margin-bottom:24px}
.tip-tab{padding:12px 24px;cursor:pointer;font-weight:600;color:var(--tip-text-secondary,#64748b);border-bottom:3px solid transparent;margin-bottom:-2px;transition:all .2s}
.tip-tab:hover{color:var(--tip-primary,#4f46e5)}
.tip-tab.active{color:var(--tip-primary,#4f46e5);border-bottom-color:var(--tip-primary,#4f46e5)}
.tip-search-row{display:flex;gap:12px;margin-bottom:20px;align-items:flex-start}
.tip-search-row input,.tip-search-row textarea{flex:1;padding:10px 14px;border:1px solid var(--tip-border,#e2e8f0);border-radius:8px;font-size:14px;font-family:inherit}
.tip-search-row textarea{min-height:120px;resize:vertical}
.tip-suggest-list{position:absolute;top:100%;left:0;right:0;background:#fff;border:1px solid var(--tip-border,#e2e8f0);border-radius:8px;max-height:200px;overflow-y:auto;z-index:50;box-shadow:0 4px 12px rgba(0,0,0,.1)}
.tip-suggest-item{padding:10px 14px;cursor:pointer;font-size:14px}
.tip-suggest-item:hover{background:var(--tip-bg-hover,#f1f5f9)}
.tip-stats-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-bottom:24px}
.tip-card-value{font-size:28px;font-weight:700;color:var(--tip-primary,#4f46e5)}
.tip-card-label{font-size:13px;color:var(--tip-text-secondary,#64748b);margin-top:4px}
.tip-bar-chart{display:flex;align-items:flex-end;gap:24px;height:220px;padding:16px 0}
.tip-bar-group{display:flex;flex-direction:column;align-items:center;gap:4px;flex:1}
.tip-bar-pair{display:flex;gap:6px;align-items:flex-end;height:180px}
.tip-bar{width:36px;border-radius:4px 4px 0 0;transition:height .4s}
.tip-bar-allowed{background:var(--tip-primary,#4f46e5)}
.tip-bar-rejected{background:#ef4444}
.tip-bar-label{font-size:12px;color:var(--tip-text-secondary,#64748b);text-align:center;margin-top:8px;word-break:break-word;max-width:80px}
.tip-bar-value{font-size:11px;font-weight:600;margin-top:2px}
.tip-legend{display:flex;gap:20px;justify-content:center;margin-bottom:12px;font-size:13px}
.tip-legend-dot{width:12px;height:12px;border-radius:3px;display:inline-block;margin-right:6px;vertical-align:middle}
.tip-predictor-list{list-style:none;padding:0;margin:0}
.tip-predictor-item{padding:16px;border:1px solid var(--tip-border,#e2e8f0);border-radius:8px;margin-bottom:12px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px}
.tip-predictor-item:hover{border-color:var(--tip-primary,#4f46e5)}
.tip-rating{font-size:24px;font-weight:700;color:var(--tip-primary,#4f46e5)}
.tip-gau-tag{display:inline-block;padding:4px 10px;border-radius:6px;background:var(--tip-bg-hover,#f1f5f9);font-size:13px;font-weight:600;margin:2px}
.tip-allowance-badge{font-size:14px;font-weight:600;padding:4px 12px;border-radius:20px}
.tip-allowance-high{background:#dcfce7;color:#166534}
.tip-allowance-mid{background:#fef9c3;color:#854d0e}
.tip-allowance-low{background:#fee2e2;color:#991b1b}
.tip-loading{display:flex;align-items:center;gap:10px;padding:40px;color:var(--tip-text-secondary,#64748b);justify-content:center}
.tip-spinner{width:24px;height:24px;border:3px solid var(--tip-border,#e2e8f0);border-top-color:var(--tip-primary,#4f46e5);border-radius:50%;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.tip-placeholder{text-align:center;padding:60px 20px;color:var(--tip-text-secondary,#64748b)}
.tip-placeholder-icon{font-size:48px;margin-bottom:16px;opacity:.4}
.tip-error-card{border-left:4px solid #ef4444;padding:16px 20px;background:#fef2f2;border-radius:8px;margin-bottom:20px;color:#991b1b}
.tip-info-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.tip-info-card{padding:16px}
.tip-info-card-label{font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:var(--tip-text-secondary,#64748b);margin-bottom:4px}
.tip-info-card-value{font-size:15px;font-weight:600;color:var(--tip-text,#1e293b)}
.tip-diagnostics-table{width:100%;border-collapse:collapse;font-size:13px}
.tip-diagnostics-table th{text-align:left;padding:8px 12px;background:var(--tip-bg-hover,#f1f5f9);font-weight:600;border-bottom:1px solid var(--tip-border,#e2e8f0)}
.tip-diagnostics-table td{padding:8px 12px;border-bottom:1px solid var(--tip-border,#e2e8f0);vertical-align:top;word-break:break-word}
.tip-diagnostics-table code{background:var(--tip-bg-hover,#f1f5f9);padding:2px 6px;border-radius:4px;font-size:12px}
.tip-word-count{font-size:12px;color:var(--tip-text-secondary,#64748b);margin-top:4px}
.tip-word-count.warn{color:#ef4444}
</style>
</head>
<body>
<div id="root"></div>
<script>
const { useState, useEffect, useMemo, useRef, useCallback } = React;
const html = htm.bind(React.createElement);
const USER_REQUEST = "Build a TriangleIP Analytics Portal with a top navigation bar of three tabs: Patent Lookup, Examiner Analysis, and Art Unit Predictor. Clicking a tab switches the main content without a full page reload, and each tab keeps its own state and error handling. Default to the Patent Lookup tab. Patent Lookup tab: a search box for a patent/application number; on submit call the patent-lookup search API and show title, patent number, status, filing date, grant date, examiner, and group art unit in cards. Examiner Analysis tab: a search box with live suggestions (min 2 chars) from the examiner suggest API; when I pick a name call BOTH the overview and allowance-rate APIs and show four stat cards (Total Applications, Grant Rate %, Average Pendency, Average Office Actions) and a bar chart of allowed vs rejected counts per category. Art Unit Predictor tab: a textarea (min 50 words) for an invention description; on Predict call the predictor API and list the predicted group art units with their confidence rating and allowance rate. Each tab shows a placeholder before any input, a loading state while fetching, and an error card on failure. Use only real API data, and include a Diagnostics panel that reflects whichever tab is active.";

function App() {
  const [activeTab, setActiveTab] = useState('patent');
  const [apiCalls, setApiCalls] = useState([]);

  async function callTip(method, path, opts, meta) {
    const res = await fetch(path, { method, ...(opts || {}) });
    const raw = await res.text();
    let body;
    try { body = JSON.parse(raw); } catch { body = raw; }
    setApiCalls(prev => prev.concat([{
      method, path, status: res.status, ok: res.ok,
      input: (meta && meta.input) || null,
      output: meta && meta.output ? meta.output(body) : body,
      mapping: (meta && meta.mapping) || null,
    }]));
    if (!res.ok) throw new Error('HTTP ' + res.status + (typeof body === 'object' && body.message ? ': ' + body.message : ''));
    return body;
  }

  return html`
    <div className="tip-page">
      <nav className="tip-navbar">
        <a className="tip-navbar-brand" href="/">TriangleIP Analytics Portal</a>
      </nav>
      <h1 className="tip-page-title">Analytics Portal</h1>
      <div className="tip-tab-bar">
        <div className=${'tip-tab' + (activeTab === 'patent' ? ' active' : '')} onClick=${() => setActiveTab('patent')}>Patent Lookup</div>
        <div className=${'tip-tab' + (activeTab === 'examiner' ? ' active' : '')} onClick=${() => setActiveTab('examiner')}>Examiner Analysis</div>
        <div className=${'tip-tab' + (activeTab === 'predictor' ? ' active' : '')} onClick=${() => setActiveTab('predictor')}>Art Unit Predictor</div>
      </div>
      ${activeTab === 'patent' && html`<${PatentLookupTab} callTip=${callTip} />`}
      ${activeTab === 'examiner' && html`<${ExaminerTab} callTip=${callTip} />`}
      ${activeTab === 'predictor' && html`<${PredictorTab} callTip=${callTip} />`}
      <${DiagnosticsPanel} apiCalls=${apiCalls} />
    </div>
  `;
}

// ─── Patent Lookup Tab ───
function PatentLookupTab({ callTip }) {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [data, setData] = useState(null);
  const [suggestions, setSuggestions] = useState([]);
  const [showSugg, setShowSugg] = useState(false);
  const suggTimer = useRef(null);
  const suggRef = useRef(null);

  function handleSearch() {
    const q = query.trim();
    if (!q) return;
    setLoading(true);
    setError(null);
    setData(null);
    setShowSugg(false);
    callTip('POST', '/tip-api/v1/patent-lookup/search', {
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: q })
    }, {
      input: { query: q },
      output: (b) => b.data && b.data.result ? { search_type: b.data.search_type, title: b.data.result.summary && b.data.result.summary.title, patent_number: b.data.result.summary && b.data.result.summary.patent_number, status: b.data.result.summary && b.data.result.summary.status } : b,
      mapping: 'data.result.summary.* -> Info cards'
    }).then(res => {
      if (res.status && res.data && res.data.result) {
        setData(res.data.result);
      } else {
        setError(res.message || 'No results found');
      }
    }).catch(err => {
      setError(err.message);
    }).finally(() => setLoading(false));
  }

  function handleKeyDown(e) {
    if (e.key === 'Enter') handleSearch();
  }

  function handleSuggInput(val) {
    setQuery(val);
    if (suggTimer.current) clearTimeout(suggTimer.current);
    if (val.trim().length >= 5) {
      suggTimer.current = setTimeout(() => {
        fetch('/tip-api/v1/patent-lookup/suggest?q=' + encodeURIComponent(val.trim()) + '&limit=8')
          .then(r => r.json())
          .then(res => {
            if (res.status && res.data && res.data.results) {
              setSuggestions(res.data.results);
              setShowSugg(true);
            }
          })
          .catch(() => {});
      }, 300);
    } else {
      setSuggestions([]);
      setShowSugg(false);
    }
  }

  function pickSuggestion(item) {
    setQuery(item.display);
    setShowSugg(false);
    setSuggestions([]);
  }

  const s = data && data.summary ? data.summary : null;

  return html`
    <div>
      <div className="tip-search-row" style=${{ position: 'relative' }}>
        <input type="text" placeholder="Enter patent, application, or publication number (e.g. 16/687,273)" value=${query} onInput=${e => handleSuggInput(e.target.value)} onKeyDown=${handleKeyDown} onFocus=${() => { if (suggestions.length) setShowSugg(true); }} />
        <button className="tip-btn tip-btn-primary" onClick=${handleSearch} disabled=${loading}>Search</button>
        ${showSugg && suggestions.length > 0 && html`
          <div className="tip-suggest-list" ref=${suggRef}>
            ${suggestions.map(item => html`
              <div key=${item.id} className="tip-suggest-item" onClick=${() => pickSuggestion(item)}>
                <div style=${{ fontWeight: 600 }}>${item.display}</div>
                <div style=${{ fontSize: 12, color: 'var(--tip-text-secondary,#64748b)' }}>${item.title || ''}</div>
              </div>
            `)}
          </div>
        `}
      </div>
      ${loading && html`<div className="tip-loading"><div className="tip-spinner"></div> Searching patent database...</div>`}
      ${error && html`<div className="tip-error-card">Error: ${error}</div>`}
      ${!loading && !error && !data && html`
        <div className="tip-placeholder">
          <div className="tip-placeholder-icon">🔍</div>
          <p>Enter a patent, application, or publication number to look up detailed information.</p>
        </div>
      `}
      ${data && s && html`
        <div className="tip-info-grid">
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Title</div>
            <div className="tip-info-card-value">${s.title || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Patent Number</div>
            <div className="tip-info-card-value">${s.patent_number || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Application Number</div>
            <div className="tip-info-card-value">${s.application_number || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Status</div>
            <div className="tip-info-card-value">
              <span className=${'tip-tag ' + statusTagClass(s.status)}>${s.status || 'N/A'}</span>
            </div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Filing Date</div>
            <div className="tip-info-card-value">${s.filing_date || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Grant Date</div>
            <div className="tip-info-card-value">${s.grant_date || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Examiner</div>
            <div className="tip-info-card-value">${s.examiner_name || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Group Art Unit</div>
            <div className="tip-info-card-value">${s.group_art_unit || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Application Type</div>
            <div className="tip-info-card-value">${s.application_type || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">Class / Subclass</div>
            <div className="tip-info-card-value">${s.class_subclass || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">First Inventor</div>
            <div className="tip-info-card-value">${s.first_inventor_name || 'N/A'}</div>
          </div>
          <div className="tip-card tip-info-card">
            <div className="tip-info-card-label">First Applicant</div>
            <div className="tip-info-card-value">${s.first_applicant_name || 'N/A'}</div>
          </div>
        </div>
      `}
    </div>
  `;
}

function statusTagClass(status) {
  if (!status) return 'tip-tag-default';
  const s = status.toLowerCase();
  if (s.includes('patent')) return 'tip-tag-success';
  if (s.includes('pend')) return 'tip-tag-primary';
  if (s.includes('abandon')) return 'tip-tag-error';
  if (s.includes('expir')) return 'tip-tag-warning';
  return 'tip-tag-default';
}

// ─── Examiner Analysis Tab ───
function ExaminerTab({ callTip }) {
  const [searchVal, setSearchVal] = useState('');
  const [suggestions, setSuggestions] = useState([]);
  const [showSugg, setShowSugg] = useState(false);
  const [selectedName, setSelectedName] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [overviewData, setOverviewData] = useState(null);
  const [allowanceData, setAllowanceData] = useState(null);
  const suggTimer = useRef(null);

  function handleInput(val) {
    setSearchVal(val);
    if (suggTimer.current) clearTimeout(suggTimer.current);
    if (val.trim().length >= 2) {
      suggTimer.current = setTimeout(() => {
        fetch('/tip-api/v1/examiner/suggest?q=' + encodeURIComponent(val.trim()))
          .then(r => r.json())
          .then(res => {
            if (res.status && res.data) {
              setSuggestions(res.data);
              setShowSugg(true);
            }
          })
          .catch(() => {});
      }, 250);
    } else {
      setSuggestions([]);
      setShowSugg(false);
    }
  }

  function pickExaminer(name) {
    setSearchVal(name);
    setSelectedName(name);
    setShowSugg(false);
    setSuggestions([]);
    setLoading(true);
    setError(null);
    setOverviewData(null);
    setAllowanceData(null);

    const body = JSON.stringify({ examiner_name: name });

    Promise.all([
      callTip('POST', '/tip-api/v1/examiner/overview', {
        headers: { 'Content-Type': 'application/json' },
        body
      }, {
        input: { examiner_name: name },
        output: (b) => b.data && b.data.ex_rule ? { total: b.data.ex_rule.profile.total, grant_rate: b.data.ex_rule.profile.grant_rate_text, avg_pendency: b.data.ex_rule.pendency.average, avg_oa: b.data.ex_rule.oa.average_oa } : b,
        mapping: 'data.ex_rule.profile.total -> Total Applications; .grant_rate_text -> Grant Rate; .pendency.average -> Avg Pendency; .oa.average_oa -> Avg OA'
      }),
      callTip('POST', '/tip-api/v1/examiner/allowance-rate', {
        headers: { 'Content-Type': 'application/json' },
        body
      }, {
        input: { examiner_name: name },
        output: (b) => b.data && b.data.ex_rule && b.data.ex_rule.allowance ? { categories: b.data.ex_rule.allowance.allowance.categories, allowed: b.data.ex_rule.allowance.allowance.series, rejected: b.data.ex_rule.allowance.allowance_rej.series } : b,
        mapping: 'data.ex_rule.allowance.allowance.categories -> Bar chart labels; .allowance.series -> Allowed bars; .allowance_rej.series -> Rejected bars'
      })
    ]).then(([ovRes, arRes]) => {
      if (ovRes.status && ovRes.data && ovRes.data.ex_rule) {
        setOverviewData(ovRes.data.ex_rule);
      } else {
        setError('Overview: ' + (ovRes.message || 'Unexpected response'));
      }
      if (arRes.status && arRes.data && arRes.data.ex_rule && arRes.data.ex_rule.allowance) {
        setAllowanceData(arRes.data.ex_rule.allowance);
      } else {
        setError('Allowance rate: ' + (arRes.message || 'Unexpected response'));
      }
    }).catch(err => {
      setError(err.message);
    }).finally(() => setLoading(false));
  }

  const profile = overviewData && overviewData.profile ? overviewData.profile : null;
  const oa = overviewData && overviewData.oa ? overviewData.oa : null;
  const pendency = overviewData && overviewData.pendency ? overviewData.pendency : null;

  const categories = allowanceData && allowanceData.allowance ? allowanceData.allowance.categories : [];
  const allowedSeries = allowanceData && allowanceData.allowance ? allowanceData.allowance.series : [];
  const rejectedSeries = allowanceData && allowanceData.allowance_rej ? allowanceData.allowance_rej.series : [];
  const maxBar = Math.max(1, ...allowedSeries, ...rejectedSeries);

  return html`
    <div>
      <div className="tip-search-row" style=${{ position: 'relative' }}>
        <input type="text" placeholder="Type examiner name (min 2 characters)" value=${searchVal} onInput=${e => handleInput(e.target.value)} />
        ${showSugg && suggestions.length > 0 && html`
          <div className="tip-suggest-list">
            ${suggestions.map(item => html`
              <div key=${item.id} className="tip-suggest-item" onClick=${() => pickExaminer(item.text)}>${item.text}</div>
            `)}
          </div>
        `}
      </div>
      ${loading && html`<div className="tip-loading"><div className="tip-spinner"></div> Loading examiner data...</div>`}
      ${error && html`<div className="tip-error-card">Error: ${error}</div>`}
      ${!loading && !error && !selectedName && html`
        <div className="tip-placeholder">
          <div className="tip-placeholder-icon">👤</div>
          <p>Start typing an examiner name to see suggestions. Select one to view their analysis.</p>
        </div>
      `}
      ${!loading && profile && html`
        <div>
          <h2 style=${{ marginBottom: 16, fontSize: 18, fontWeight: 600 }}>${profile.name || selectedName}</h2>
          <div className="tip-stats-row">
            <div className="tip-card">
              <div className="tip-card-value">${profile.total || 0}</div>
              <div className="tip-card-label">Total Applications</div>
            </div>
            <div className="tip-card">
              <div className="tip-card-value">${profile.grant_rate_text || 0}%</div>
              <div className="tip-card-label">Grant Rate</div>
            </div>
            <div className="tip-card">
              <div className="tip-card-value">${pendency ? pendency.average : 'N/A'}</div>
              <div className="tip-card-label">Average Pendency</div>
            </div>
            <div className="tip-card">
              <div className="tip-card-value">${oa ? oa.average_oa : 0}</div>
              <div className="tip-card-label">Average Office Actions</div>
            </div>
          </div>
          ${categories.length > 0 && html`
            <div className="tip-card">
              <h3 style=${{ marginBottom: 12, fontSize: 16, fontWeight: 600 }}>Allowance Rate by Category</h3>
              <div className="tip-legend">
                <span><span className="tip-legend-dot" style=${{ background: 'var(--tip-primary,#4f46e5)' }}></span>Allowed</span>
                <span><span className="tip-legend-dot" style=${{ background: '#ef4444' }}></span>Rejected</span>
              </div>
              <div className="tip-bar-chart">
                ${categories.map((cat, i) => {
                  const aH = Math.max(4, (allowedSeries[i] || 0) / maxBar * 160);
                  const rH = Math.max(4, (rejectedSeries[i] || 0) / maxBar * 160);
                  return html`
                    <div className="tip-bar-group" key=${i}>
                      <div className="tip-bar-pair">
                        <div className="tip-bar tip-bar-allowed" style=${{ height: aH + 'px' }} title=${'Allowed: ' + (allowedSeries[i] || 0)}></div>
                        <div className="tip-bar tip-bar-rejected" style=${{ height: rH + 'px' }} title=${'Rejected: ' + (rejectedSeries[i] || 0)}></div>
                      </div>
                      <div className="tip-bar-value">${allowedSeries[i] || 0} / ${rejectedSeries[i] || 0}</div>
                      <div className="tip-bar-label">${cat}</div>
                    </div>
                  `;
                })}
              </div>
            </div>
          `}
        </div>
      `}
    </div>
  `;
}

// ─── Art Unit Predictor Tab ───
function PredictorTab({ callTip }) {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [result, setResult] = useState(null);

  const wordCount = text.trim() ? text.trim().split(/\s+/).length : 0;
  const canPredict = wordCount >= 50;

  function handlePredict() {
    if (!canPredict) return;
    setLoading(true);
    setError(null);
    setResult(null);

    const fd = new FormData();
    fd.append('data_text', text.trim());
    fd.append('type', 'gau');

    callTip('POST', '/tip-api/v1/predictor/predict', {
      body: fd
    }, {
      input: { data_text: text.trim().substring(0, 80) + '...', type: 'gau' },
      output: (b) => b.data ? { rating_count: b.data.rating && b.data.rating.length, allowance_count: b.data.allowance && b.data.allowance.length, terms_count: b.data.significant_terms && b.data.significant_terms.term_gau_map ? Object.keys(b.data.significant_terms.term_gau_map).length : 0 } : b,
      mapping: 'data.rating[].group_art_units -> GAU list; data.allowance[].allowance_rate -> Allowance rates'
    }).then(res => {
      if (res.status && res.data) {
        setResult(res.data);
      } else {
        setError(res.message || 'Prediction failed');
      }
    }).catch(err => {
      setError(err.message);
    }).finally(() => setLoading(false));
  }

  const ratings = result && result.rating ? result.rating : [];
  const allowances = result && result.allowance ? result.allowance : [];
  const gauTitles = result && result.gau_titles ? result.gau_titles : {};

  function allowanceClass(rate) {
    if (rate >= 70) return 'tip-allowance-high';
    if (rate >= 40) return 'tip-allowance-mid';
    return 'tip-allowance-low';
  }

  return html`
    <div>
      <div className="tip-search-row" style=${{ flexDirection: 'column' }}>
        <textarea placeholder="Describe your invention in at least 50 words..." value=${text} onInput=${e => setText(e.target.value)}></textarea>
        <div style=${{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <button className="tip-btn tip-btn-primary" onClick=${handlePredict} disabled=${loading || !canPredict}>Predict Art Units</button>
          <span className=${'tip-word-count' + (!canPredict && wordCount > 0 ? ' warn' : '')}>${wordCount} / 50 words minimum</span>
        </div>
      </div>
      ${loading && html`<div className="tip-loading"><div className="tip-spinner"></div> Predicting group art units...</div>`}
      ${error && html`<div className="tip-error-card">Error: ${error}</div>`}
      ${!loading && !error && !result && html`
        <div className="tip-placeholder">
          <div className="tip-placeholder-icon">🤖</div>
          <p>Describe your invention above (at least 50 words) and click Predict to see the most likely Group Art Units.</p>
        </div>
      `}
      ${result && html`
        <div>
          ${ratings.length > 0 && html`
            <div className="tip-card" style=${{ marginBottom: 20 }}>
              <h3 style=${{ marginBottom: 16, fontSize: 16, fontWeight: 600 }}>Predicted Group Art Units</h3>
              <ul className="tip-predictor-list">
                ${ratings.map((r, i) => {
                  const gaus = (r.group_art_units || '').split(',').map(g => g.trim()).filter(Boolean);
                  return html`
                    <li key=${i} className="tip-predictor-item">
                      <div>
                        <div style=${{ marginBottom: 8 }}>Confidence Rating</div>
                        <div className="tip-rating">${r.rating} / 5</div>
                      </div>
                      <div style=${{ flex: 1 }}>
                        <div style=${{ marginBottom: 6, fontSize: 13, color: 'var(--tip-text-secondary,#64748b)' }}>Group Art Units:</div>
                        <div>
                          ${gaus.map(g => html`
                            <span key=${g} className="tip-gau-tag" title=${gauTitles[g] || ''}>${g}${gauTitles[g] ? ' - ' + gauTitles[g] : ''}</span>
                          `)}
                        </div>
                      </div>
                    </li>
                  `;
                })}
              </ul>
            </div>
          `}
          ${allowances.length > 0 && html`
            <div className="tip-card">
              <h3 style=${{ marginBottom: 16, fontSize: 16, fontWeight: 600 }}>Allowance Rates by Art Unit</h3>
              <div className="tip-table-wrap">
                <table className="tip-table">
                  <thead>
                    <tr>
                      <th>Group Art Unit</th>
                      <th>Class</th>
                      <th>Allowance Rate</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${allowances.map((a, i) => html`
                      <tr key=${i}>
                        <td>${a.group_art || 'N/A'}</td>
                        <td>${a.class || 'N/A'}</td>
                        <td><span className=${'tip-allowance-badge ' + allowanceClass(a.allowance_rate)}>${a.allowance_rate != null ? a.allowance_rate + '%' : 'N/A'}</span></td>
                      </tr>
                    `)}
                  </tbody>
                </table>
              </div>
            </div>
          `}
        </div>
      `}
    </div>
  `;
}

// ─── Diagnostics Panel ───
function DiagnosticsPanel({ apiCalls }) {
  return html`
    <details className="tip-card" style=${{ marginTop: 32 }}>
      <summary style=${{ cursor: 'pointer', fontWeight: 600, fontSize: 15 }}>Diagnostics</summary>
      <div style=${{ marginTop: 16 }}>
        <div style=${{ marginBottom: 12 }}>
          <strong>Request:</strong>
          <div style=${{ marginTop: 4, fontSize: 13, color: 'var(--tip-text-secondary,#64748b)', whiteSpace: 'pre-wrap', background: 'var(--tip-bg-hover,#f1f5f9)', padding: 12, borderRadius: 8 }}>${USER_REQUEST}</div>
        </div>
        ${apiCalls.length === 0 && html`
          <div style=${{ color: 'var(--tip-text-secondary,#64748b)', fontSize: 13, fontStyle: 'italic' }}>No API calls yet. Perform a search to see diagnostics.</div>
        `}
        ${apiCalls.length > 0 && html`
          <div className="tip-table-wrap">
            <table className="tip-diagnostics-table">
              <thead>
                <tr>
                  <th>#</th>
                  <th>Method</th>
                  <th>Path</th>
                  <th>Status</th>
                  <th>Input Parameters</th>
                  <th>Output Fields</th>
                  <th>Field Mapping</th>
                </tr>
              </thead>
              <tbody>
                ${apiCalls.map((call, i) => html`
                  <tr key=${i}>
                    <td>${i + 1}</td>
                    <td><code>${call.method}</code></td>
                    <td><code>${call.path}</code></td>
                    <td>
                      <span className=${'tip-tag ' + (call.ok ? 'tip-tag-success' : 'tip-tag-error')}>${call.status}</span>
                    </td>
                    <td>${call.input ? html`<pre style=${{ margin: 0, fontSize: 12, whiteSpace: 'pre-wrap' }}>${JSON.stringify(call.input, null, 2)}</pre>` : '\u2014'}</td>
                    <td>${call.output ? html`<pre style=${{ margin: 0, fontSize: 12, whiteSpace: 'pre-wrap' }}>${typeof call.output === 'string' ? call.output : JSON.stringify(call.output, null, 2)}</pre>` : '\u2014'}</td>
                    <td style=${{ fontSize: 12 }}>${call.mapping || '\u2014'}</td>
                  </tr>
                `)}
              </tbody>
            </table>
          </div>
        `}
      </div>
    </details>
  `;
}

ReactDOM.createRoot(document.getElementById('root')).render(html`<${App} />`);
</script>
</body>
</html>
"""
