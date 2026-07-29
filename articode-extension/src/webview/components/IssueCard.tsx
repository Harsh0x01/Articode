import React from "react";

interface IssueCardProps {
  rule: string;
  severity: string;
  message: string;
  line: number;
  onFix?: () => void;
}

const severityColors: Record<string, string> = {
  error: "#ff4444",
  warning: "#ffaa00",
  hint: "#44aaff",
};

export default function IssueCard({ rule, severity, message, line, onFix }: IssueCardProps) {
  const color = severityColors[severity] || "#888";

  return (
    <div
      style={{
        background: "#1a1a2e",
        borderRadius: "8px",
        padding: "12px",
        borderLeft: `4px solid ${color}`,
        marginBottom: "8px",
      }}
    >
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <span style={{ fontSize: "11px", color: "#666", fontFamily: "monospace" }}>
          L{line}
        </span>
        <span
          style={{
            fontSize: "10px",
            padding: "2px 6px",
            borderRadius: "4px",
            background: color + "22",
            color,
          }}
        >
          {severity}
        </span>
      </div>
      <div style={{ color: "#ccc", fontSize: "13px", marginTop: "4px" }}>{message}</div>
      <div style={{ display: "flex", justifyContent: "space-between", marginTop: "6px" }}>
        <span style={{ fontSize: "11px", color: "#888" }}>{rule}</span>
        {onFix && (
          <button
            onClick={onFix}
            style={{
              background: "#12D6E8",
              color: "#000",
              border: "none",
              borderRadius: "4px",
              padding: "2px 8px",
              fontSize: "11px",
              cursor: "pointer",
            }}
          >
            Fix
          </button>
        )}
      </div>
    </div>
  );
}
