import { useState } from "react";
import {
  Activity,
  ArrowRight,
  Bot,
  CheckCircle2,
  Clock3,
  Command,
  FileText,
  History,
  LayoutDashboard,
  LockKeyhole,
  Play,
  ShieldCheck,
  Sparkles,
  Workflow,
  Zap,
} from "lucide-react";

import "./App.css";

const NAV_ITEMS = [
  { name: "Dashboard", icon: LayoutDashboard },
  { name: "Workflows", icon: Workflow },
  { name: "Activity Logs", icon: History },
  { name: "Reports", icon: FileText },
];

const EXAMPLE_PROMPTS = [
  {
    label: "Product comparison",
    prompt: "Compare three laptops based on price and performance",
  },
  {
    label: "Failed payment",
    prompt: "Investigate a failed payment and identify its cause",
  },
  {
    label: "Monthly report",
    prompt: "Generate and export a monthly activity report",
  },
];

function App() {
  const [intent, setIntent] = useState("");
  const [submittedIntent, setSubmittedIntent] = useState("");
  const [activeNav, setActiveNav] = useState("Dashboard");
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    const cleanedIntent = intent.trim();
    if (!cleanedIntent) return;

    setSubmittedIntent(cleanedIntent);
    setLoading(true);
    setError("");
    setAnalysis(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/execute", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text: cleanedIntent }),
      });


      const data = await response.json();

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      setAnalysis(data);

    } catch (err) {
      setError(err.message || "Something went wrong. Please try again.");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      {/* Sidebar */}
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">
            <Command size={25} />
          </div>
          <div>
            <h2>WebIntentOS</h2>
            <span>INTELLIGENT AUTOMATION</span>
          </div>
        </div>

        <div className="workspace">
          <span className="workspace-dot" />
          Hackathon Workspace
        </div>

        <p className="nav-heading">WORKSPACE</p>

        <nav className="navigation">
          {NAV_ITEMS.map(({ name, icon: Icon }) => (
            <button
              key={name}
              type="button"
              className={`nav-item ${activeNav === name ? "active" : ""}`}
              onClick={() => setActiveNav(name)}
            >
              <Icon size={19} />
              {name}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="security-card">
            <ShieldCheck size={21} />
            <div>
              <strong>Security Active</strong>
              <p>Permission validation enabled</p>
            </div>
          </div>

          <div className="user-profile">
            <div className="avatar">A</div>
            <div>
              <strong>Admin User</strong>
              <p>Administrator</p>
            </div>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        <header className="topbar">
          <div>
            <p className="breadcrumb">Workspace / {activeNav}</p>
            <h2>{activeNav}</h2>
          </div>

          <div className="topbar-right">
            <span className="status">
              <span className="status-dot" />
              System Online
            </span>
            <div className="avatar">A</div>
          </div>
        </header>

        <section className="welcome-section">
          <div>
            <span className="eyebrow">
              <Sparkles size={15} />
              INTELLIGENT WEB AUTOMATION
            </span>

            <h1>
              Turn your intent into <span>action.</span>
            </h1>

            <p>
              Describe what you want to accomplish. WebIntentOS will plan,
              validate, and execute the required workflow.
            </p>
          </div>

          <div className="welcome-icon">
            <Bot size={65} />
          </div>
        </section>

        {/* Intent Input */}
        <section className="intent-card">
          <div className="section-title">
            <div className="title-icon">
              <Zap size={20} />
            </div>
            <div>
              <h3>Command Center</h3>
              <p>What would you like WebIntentOS to do?</p>
            </div>
          </div>

          <form onSubmit={handleSubmit}>
            <textarea
              value={intent}
              onChange={(e) => setIntent(e.target.value)}
              placeholder="Example: Compare three laptops based on price, performance, and customer ratings..."
              rows={4}
            />

            <div className="input-footer">
              <span>Describe your task in natural language</span>

              <button
                type="submit"
                className="run-button"
                disabled={!intent.trim() || loading}
              >
                <Play size={16} />
                {loading ? "Executing..." : "Generate Workflow"}
                <ArrowRight size={16} />
              </button>
            </div>
          </form>

          <div className="examples">
            <span>TRY AN EXAMPLE</span>

            {EXAMPLE_PROMPTS.map((example) => (
              <button
                key={example.label}
                type="button"
                onClick={() => setIntent(example.prompt)}
              >
                {example.label}
              </button>
            ))}
          </div>
        </section>

        {/* Workflow Execution */}
        <section className="workflow-card">
          <div className="card-heading">
            <div>
              <h3>
                <Workflow size={19} />
                Workflow Execution
              </h3>
              <p>Intent processing and execution pipeline</p>
            </div>

            <span className="preview-badge">LIVE API</span>
          </div>

          {!submittedIntent ? (
            <div className="empty-state">
              <Bot size={38} />
              <h3>Waiting for your intent</h3>
              <p>Enter a command above to generate its workflow.</p>
            </div>
          ) : (
            <div className="workflow-content">
              <div className="submitted-intent">
                <span>YOUR REQUEST</span>
                <p>{submittedIntent}</p>
              </div>

              {loading && (
                <p className="preview-note">
                  Analyzing intent with FastAPI...
                </p>
              )}

              {error && (
                <p className="preview-note" style={{ color: "#f87171" }}>
                  {error}
                </p>
              )}


              {analysis && (
                <div className="execution-results">
                  <h2>Workflow Execution Results</h2>

                  <p>
                    Status: {analysis.status || "Unknown"}
                  </p>

                  <p>
                    Success: {String(analysis.success)}
                  </p>

                  {analysis.status === "clarification_required" && (
                    <div className="preview-note">
                      <h3>More information needed</h3>
                      <p>
                        {analysis.message ||
                          "Please provide more details about your request."}
                      </p>
                    </div>
                  )}

                  <h3>Generated Workflow</h3>

                  {analysis.plan?.steps?.map((step, index) => (
                    <div className="workflow-step" key={index}>
                      <span>{index + 1}.</span> {step}
                    </div>
                  ))}

                  <h3>Permission Validation</h3>

                  <pre>
                    {JSON.stringify(analysis.permissions, null, 2)}
                  </pre>

                  <h3>Execution Details</h3>

                  <pre>
                    {JSON.stringify(analysis.execution, null, 2)}
                  </pre>
                </div>
              )}

            </div>
          )}
        </section>

        {/* System Overview */}
        <section className="overview-grid">
          <div className="overview-card">
            <Activity size={21} />
            <p>Execution Engine</p>
            <h3>Ready</h3>
          </div>

          <div className="overview-card">
            <LockKeyhole size={21} />
            <p>Permission Layer</p>
            <h3>Enabled</h3>
          </div>

          <div className="overview-card">
            <CheckCircle2 size={21} />
            <p>Verification</p>
            <h3>Configured</h3>
          </div>
        </section>

        <footer>
          <span>WebIntentOS © 2026</span>
          <span>Built for intelligent web navigation</span>
        </footer>
      </main>
    </div>
  );
}

export default App;