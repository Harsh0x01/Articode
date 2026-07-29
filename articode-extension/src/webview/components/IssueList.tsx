import React from "react";

interface Issue {
  rule?: string;
  severity?: string;
  message?: string;
  line?: number;
}

interface IssueListProps {
  issues: Issue[];
}

const severityColors: Record<string, string> = {
  error: "#ff4444",
  warning: "#ffaa00",
  hint: "#44aaff",
};

export default function IssueList({ issues }: IssueListProps) {
  if (issues.length === 0) {
    return <p style={{ color: "#888" }}>No issues found. Great documentation!</p>;
  }

  return (
    <div>
      {issues.map((issue, i) => (
        <div
          key={i}
          style={{
            display: "flex",
            alignItems: "center",
            gap: "8px",
            padding: "8px 12px",
            borderLeft: `3px solid ${severityColors[issue.severity || "hint"] || "#888"}`,
            marginBottom: "4px",
            background: "#1a1a2e",
            borderRadius: "4px",
          }}
        >
          <span style={{ fontSize: "12px", color: "#666", minWidth: "40px" }}>
            L{issue.line}
          </span>
          <span style={{ fontSize: "12px", color: "#888", minWidth: "80px" }}>
            {issue.rule}
          </span>
          <span style={{ flex: 1 }}>{issue.message}</span>
        </div>
      ))}
    </div>
  );
}
