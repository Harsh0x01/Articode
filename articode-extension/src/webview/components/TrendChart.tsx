import React from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

interface TrendChartProps {
  data: Record<string, number>;
}

export default function TrendChart({ data }: TrendChartProps) {
  const chartData = Object.entries(data).map(([rule, count]) => ({
    rule,
    count,
  }));

  if (chartData.length === 0) {
    return (
      <div
        style={{
          background: "#1a1a2e",
          borderRadius: "12px",
          padding: "24px",
          flex: 1,
          minWidth: "300px",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <span style={{ color: "#888" }}>No issues to display</span>
      </div>
    );
  }

  return (
    <div
      style={{
        background: "#1a1a2e",
        borderRadius: "12px",
        padding: "24px",
        flex: 1,
        minWidth: "300px",
      }}
    >
      <div style={{ fontSize: "14px", color: "#888", marginBottom: "16px" }}>
        Issues by Rule
      </div>
      <ResponsiveContainer width="100%" height={200}>
        <BarChart data={chartData}>
          <XAxis dataKey="rule" tick={{ fill: "#888", fontSize: 10 }} />
          <YAxis tick={{ fill: "#888", fontSize: 10 }} allowDecimals={false} />
          <Tooltip
            contentStyle={{ background: "#1a1a2e", border: "none", borderRadius: "8px" }}
            labelStyle={{ color: "#fff" }}
          />
          <Bar dataKey="count" fill="#12D6E8" radius={[4, 4, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
