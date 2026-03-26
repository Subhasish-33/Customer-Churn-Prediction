import React, { useState } from 'react';
import './App.css';
import { Link2, Calendar, MoreHorizontal, Sparkles, Send, ShieldAlert } from 'lucide-react';

const mockData = [
  {
    user_id: 1024,
    churn_probability: 0.89,
    churn_risk: "High",
    top_reasons: ["Long latency since login", "Declining consumption"],
    retention_action: "20% Discount Coupon"
  },
  {
    user_id: 1056,
    churn_probability: 0.45,
    churn_risk: "Medium",
    top_reasons: ["Low session duration"],
    retention_action: "Content Recommendations"
  },
  {
    user_id: 1145,
    churn_probability: 0.76,
    churn_risk: "High",
    top_reasons: ["Declining trend", "Low variety"],
    retention_action: "Personalized Outreach"
  }
];

function App() {
  const [customers] = useState(mockData);

  const handleReengage = (userId) => {
    alert(`Re-engagement flow triggered for User ${userId}`);
  };

  return (
    <div className="dashboard">
      <nav className="navbar">
        <div className="logo">
          <ShieldAlert size={24} color="#3b82f6" fill="#3b82f6" fillOpacity={0.1} />
          ChurnGuard AI
        </div>
      </nav>

      <div className="header-section">
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <h1>Retention Intelligence</h1>
          <div style={{ background: 'white', padding: '0.4rem', borderRadius: '50%', border: '1px solid #e5e7eb' }}>
            <Sparkles size={16} color="#3b82f6" />
          </div>
        </div>
        <div className="date-selector">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', padding: '0.4rem 0.8rem', borderRight: '1px solid #f3f4f6' }}>
            <Calendar size={14} />
            <span style={{ fontSize: '0.8rem', fontWeight: 600 }}>Jan 01 – July 31</span>
          </div>
          <div style={{ padding: '0.4rem 0.8rem', fontSize: '0.8rem', color: '#9ca3af' }}>
            compared to <span style={{ color: '#111827', fontWeight: 600, marginLeft: '0.5rem' }}>Aug 01 – Dec 31</span>
          </div>
        </div>
      </div>

      <div className="main-grid">
        <div className="card">
          <div className="card-header">
            <h2>High-Risk Customer Intelligence</h2>
            <MoreHorizontal size={20} color="#9ca3af" />
          </div>
          
          <div className="customer-list">
            <div className="customer-row header" style={{ background: 'transparent', border: 'none', padding: '0 1.5rem 0.5rem 1.5rem', marginBottom: 0 }}>
              <div style={{ fontSize: '0.7rem', color: '#9ca3af', fontWeight: 800 }}>ID</div>
              <div style={{ fontSize: '0.7rem', color: '#9ca3af', fontWeight: 800 }}>CHURN RISK</div>
              <div style={{ fontSize: '0.7rem', color: '#9ca3af', fontWeight: 800 }}>BEHAVIORAL INSIGHTS (SHAP)</div>
              <div style={{ fontSize: '0.7rem', color: '#9ca3af', fontWeight: 800 }}>RETENTION STRATEGY</div>
              <div />
            </div>
            {customers.map((c) => (
              <div key={c.user_id} className="customer-row">
                <div className="user-id">#{c.user_id}</div>
                <div className="risk-score">
                  <div className={`risk-pill risk-${c.churn_risk.toLowerCase()}`}>
                    {Math.round(c.churn_probability * 100)}% {c.churn_risk}
                  </div>
                </div>
                <div className="reasons">
                  {c.top_reasons.map(r => <span key={r} className="tag">{r}</span>)}
                </div>
                <div className="action-text">{c.retention_action}</div>
                <button className="btn-action" onClick={() => handleReengage(c.user_id)}>
                  <Send size={14} />
                </button>
              </div>
            ))}
          </div>

          <div style={{ marginTop: '2.5rem' }}>
            <h2 style={{ fontSize: '0.85rem', color: '#4b5563', marginBottom: '1.5rem' }}>Churn Probability Distribution</h2>
            <div className="chart-container" style={{ height: '140px', marginTop: 0 }}>
              <ChartBar label="0-20%" value="1,240" height="30%" active={false} />
              <ChartBar label="20-40%" value="840" height="45%" active={false} />
              <ChartBar label="40-60%" value="450" height="60%" active={false} />
              <ChartBar label="60-80%" value="280" height="85%" active={true} />
              <ChartBar label="80-100%" value="128" height="100%" active={true} color="#ef4444" />
            </div>
          </div>

          <div className="ai-bar">
            <Sparkles size={18} color="#3b82f6" />
            <div style={{ fontSize: '0.85rem', fontWeight: 600 }}>Actionable Insight</div>
            <input 
              readOnly 
              className="ai-input" 
              value="Predictive model suggests User #1024 has an 89% probability of churn due to inactivity." 
            />
          </div>
        </div>

        <div className="card">
          <div className="stat-card">
            <h2>At-Risk Revenue</h2>
            <div className="stat-num">$12,480</div>
            <div style={{ fontSize: '0.85rem', color: '#f43f5e', fontWeight: 600 }}>+4.2% projected churn</div>
          </div>
          <div className="stat-card" style={{ marginTop: '2rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <span style={{ fontSize: '0.85rem', color: '#6b7280' }}>High Risk Users</span>
              <span style={{ fontSize: '0.85rem', fontWeight: 700 }}>128</span>
            </div>
            <div className="mini-chart"><div className="mini-chart-fill" style={{ width: '85%', background: '#f43f5e' }}></div></div>
          </div>
          <div className="stat-card" style={{ marginTop: '1.5rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '1rem' }}>
              <span style={{ fontSize: '0.85rem', color: '#6b7280' }}>Medium Risk Users</span>
              <span style={{ fontSize: '0.85rem', fontWeight: 700 }}>452</span>
            </div>
            <div className="mini-chart"><div className="mini-chart-fill" style={{ width: '60%', background: '#f59e0b' }}></div></div>
          </div>
        </div>
      </div>

      <div className="bottom-grid">
        <div className="card">
          <div className="card-header">
            <h2>Retention Forecast</h2>
            <MoreHorizontal size={18} color="#9ca3af" />
          </div>
          <div style={{ fontSize: '2rem', fontWeight: 800, marginBottom: '0.5rem' }}>92.4%</div>
          <div style={{ fontSize: '0.75rem', color: '#10b981', fontWeight: 700, marginBottom: '1.5rem' }}>↑ 1.2% VS LAST MONTH</div>
          <svg className="line-chart-svg" viewBox="0 0 400 100">
            <path d="M0,80 C50,70 80,90 120,60 C150,40 180,70 220,30 C250,10 300,40 400,20" />
            <circle cx="400" cy="20" r="4" fill="#3b82f6" />
          </svg>
        </div>

        <div className="card">
          <div className="card-header">
            <h2>Feature Importance (SHAP)</h2>
            <MoreHorizontal size={18} color="#9ca3af" />
          </div>
          <div className="chart-container" style={{ height: '180px', marginTop: '1rem' }}>
            <ChartBar label="Latency" value="45" height="90%" active={true} />
            <ChartBar label="Usage" value="30" height="70%" active={false} />
            <ChartBar label="Support" value="25" height="55%" active={false} />
            <ChartBar label="Cohort" value="15" height="35%" active={false} />
            <ChartBar label="Genre" value="10" height="20%" active={false} />
          </div>
        </div>

        <div className="card">
          <div className="card-header">
            <h2>Model Confidence</h2>
            <MoreHorizontal size={18} color="#9ca3af" />
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '2rem', marginTop: '1rem' }}>
            <div className="radial-progress" style={{ 
              background: 'conic-gradient(#3b82f6 98%, #f3f4f6 0)',
              borderRadius: '50%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center'
            }}>
              <div style={{ background: 'white', width: '60px', height: '60px', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '1.1rem', fontWeight: 800 }}>0.98</div>
            </div>
            <div>
              <div style={{ fontSize: '0.9rem', fontWeight: 700 }}>ROC-AUC Score</div>
              <div style={{ fontSize: '0.8rem', color: '#6b7280', marginTop: '0.2rem' }}>Exceptional Accuracy</div>
            </div>
          </div>
        </div>

        <div className="card" style={{ background: 'linear-gradient(135deg, #1e293b 0%, #0f172a 100%)', color: 'white' }}>
           <div style={{ height: '100%', display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
             <h2 style={{ color: 'rgba(255,255,255,0.6)', fontSize: '0.8rem' }}>Insight of the day</h2>
             <p style={{ fontSize: '1.1rem', fontWeight: 500, marginTop: '1rem', lineHeight: 1.4 }}>
               Users with <span style={{ color: '#3b82f6', fontWeight: 800 }}>Genre Diversity {'>'} 3</span> are 4x more likely to remain active.
             </p>
           </div>
        </div>
      </div>
    </div>
  );
}

function ChartBar({ label, value, height, active, color }) {
  return (
    <div className="chart-bar-group">
      <div className="bar-label" style={{ display: 'flex', justifyContent: 'space-between', width: '100%' }}>
        <span>{label}</span>
        {active && <span style={{ color: color || '#2563eb' }}>{value}</span>}
      </div>
      <div className="bar-visual" style={{ 
        height: height, 
        opacity: active ? 1 : 0.4,
        '--bar-color': color || (active ? 'linear-gradient(180deg, #3b82f6 0%, #2563eb 100%)' : '#e5e7eb')
      }} />
    </div>
  );
}

export default App;
