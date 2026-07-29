import React from "react";
import HealthScore from "./components/HealthScore";
import IssueList from "./components/IssueList";
import TrendChart from "./components/TrendChart";

interface DashboardData {
  health_score: number;
  issues_by_rule: Record<string, number>;
  issue_count: number;
  feedback_count: number;
  feedback_avg_rating: number;
  vector_doc_count: number;
  uptime: number;
  model: string;
}

export default function Dashboard() {
  const [data, setData] = React.useState<DashboardData | null>(null);
  const [error, setError] = React.useState<string | null>(null);

  React.useEffect(() => {
    const handler = (event: MessageEvent) => {
      const msg = event.data;
      if (msg.command === "dashboardData") {
        setData(msg.data);
        setError(null);
      } else if (msg.command === "dashboardError") {
        setError(msg.error);
      }
    };
    window.addEventListener("message", handler);

    const vscode = (window as any).acquireVsCodeApi?.();
    if (vscode) {
      vscode.postMessage({ command: "getDashboardData" });
    }

    return () => window.removeEventListener("message", handler);
  }, []);

  const issues = data
    ? Object.entries(data.issues_by_rule).map(([rule, count]) => ({
        rule,
        count,
        message: `${count} issue(s)`,
        line: 0,
        severity: "hint" as const,
      }))
    : [];

  return (
    <main style={{ padding: "16px", fontFamily: "system-ui, sans-serif" }}>
      <h1 style={{ fontSize: "24px", marginBottom: "16px" }}>Articode Dashboard</h1>

      {error && (
        <div style={{ color: "#ff4444", marginBottom: "12px" }}>
          Error: {error}
        </div>
      )}

      <div style={{ display: "flex", gap: "16px", flexWrap: "wrap" }}>
        <HealthScore score={data?.health_score ?? 0} />
        <TrendChart data={data?.issues_by_rule ?? {}} />
      </div>

      <div style={{ display: "flex", gap: "24px", marginTop: "16px", flexWrap: "wrap" }}>
        <StatCard label="Issues" value={data?.issue_count ?? 0} />
        <StatCard label="Feedback" value={data?.feedback_count ?? 0} />
        <StatCard label="Avg Rating" value={data ? data.feedback_avg_rating.toFixed(1) : "—"} />
        <StatCard label="Vector Docs" value={data?.vector_doc_count ?? 0} />
        <StatCard label="Model" value={data?.model ?? "—"} />
        <StatCard label="Uptime" value={data ? `${data.uptime}s` : "—"} />
      </div>

      <div style={{ marginTop: "24px" }}>
        <h2>Issues by Rule</h2>
        <IssueList issues={issues} />
      </div>
    </main>
  );
}

function StatCard({ label, value }: { label: string; value: string | number }) {
  return (
    <div
      style={{
        background: "#1a1a2e",
        borderRadius: "8px",
        padding: "12px 20px",
        textAlign: "center",
        minWidth: "100px",
      }}
    >
      <div style={{ fontSize: "12px", color: "#888" }}>{label}</div>
      <div style={{ fontSize: "24px", fontWeight: 700, color: "#12D6E8" }}>{value}</div>
    </div>
  );
}
