import { useState } from "react";
import {
  CheckCircle2,
  XCircle,
  Layers,
  Target,
  Activity,
  Gauge,
  Download,
  Info,
  AlertTriangle,
  ShieldCheck,
  Database,
} from "lucide-react";
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  Legend,
} from "recharts";

import cmData from "../data/fasttext_confusion_matrix.json";
import reportData from "../data/fasttext_classification_report.json";
import comparisonData from "../data/model_comparison.json";

const SHORT_LABELS = {
  "Billing and Payments": "Billing",
  "Customer Service": "Cust. Service",
  "IT Support": "IT Support",
  "Product Support": "Product",
  "Returns and Exchanges": "Returns",
  "Technical Support": "Technical",
};

function fmtPct(value, digits = 2) {
  if (value == null || Number.isNaN(value)) return "—";
  return `${(value * 100).toFixed(digits)}%`;
}

function getHeatmapColors(value, maxVal, isDiagonal) {
  const ratio = maxVal > 0 ? Math.min(1, Math.max(0, value / maxVal)) : 0;
  if (isDiagonal) {
    const alpha = 0.22 + ratio * 0.72;
    return {
      backgroundColor: `rgba(37, 99, 235, ${alpha.toFixed(3)})`,
      color: ratio > 0.45 ? "#ffffff" : "#172033",
    };
  }
  const alpha = value === 0 ? 0.02 : 0.07 + ratio * 0.62;
  return {
    backgroundColor: `rgba(59, 130, 246, ${alpha.toFixed(3)})`,
    color: ratio > 0.56 ? "#ffffff" : "#1e293b",
  };
}

function KpiCard({ title, value, subtitle, icon: Icon }) {
  return (
    <div className="metric-card">
      <div className="metric-top">
        <span>{title}</span>
        <div className="metric-icon">
          <Icon size={18} />
        </div>
      </div>
      <strong className="metric-value">{value}</strong>
      <span className="metric-subtitle">{subtitle}</span>
    </div>
  );
}

export default function ModelPerformance() {
  const [matrixMode, setMatrixMode] = useState("counts");
  const [selectedModelId, setSelectedModelId] = useState("fasttext");
  const [activeCell, setActiveCell] = useState(null);

  const overall = cmData.overall;
  const labels = cmData.labels;
  const rawMatrix = cmData.matrix;
  const normMatrix = cmData.normalized_matrix;
  const activeMatrix = matrixMode === "counts" ? rawMatrix : normMatrix;
  const maxVal =
    matrixMode === "counts"
      ? Math.max(...rawMatrix.flat())
      : 1.0;

  const classChartData = cmData.per_class.map((item) => ({
    name: SHORT_LABELS[item.queue] || item.queue,
    fullName: item.queue,
    Precision: Number((item.precision * 100).toFixed(2)),
    Recall: Number((item.recall * 100).toFixed(2)),
    "F1-Score": Number((item.f1_score * 100).toFixed(2)),
  }));

  const baselineModel = comparisonData.models.find((m) => m.id === "baseline");
  const fasttextModel = comparisonData.models.find((m) => m.id === "fasttext");
  const modelComparisonChart = [
    {
      metric: "Test Accuracy (%)",
      Baseline: Number(((baselineModel?.test_accuracy || 0) * 100).toFixed(2)),
      FastText: Number(((fasttextModel?.test_accuracy || 0) * 100).toFixed(2)),
    },
    {
      metric: "Macro F1-Score (%)",
      Baseline: Number(((baselineModel?.test_macro_f1 || 0) * 100).toFixed(2)),
      FastText: Number(((fasttextModel?.test_macro_f1 || 0) * 100).toFixed(2)),
    },
  ];

  const thresholdInfo = cmData.confidence_threshold_analysis;

  function downloadAggregateResults() {
    const blob = new Blob([JSON.stringify(cmData, null, 2)], {
      type: "application/json",
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "fasttext_evaluation_summary.json";
    a.click();
    URL.revokeObjectURL(url);
  }

  function downloadClassificationCsv() {
    const header = ["Category", "Precision", "Recall", "F1-Score", "Test Samples"];
    const rows = cmData.per_class.map((row) => [
      `"${row.queue}"`,
      row.precision.toFixed(6),
      row.recall.toFixed(6),
      row.f1_score.toFixed(6),
      row.support,
    ]);
    rows.push([
      '"Macro Avg"',
      overall.macro_precision.toFixed(6),
      overall.macro_recall.toFixed(6),
      overall.macro_f1.toFixed(6),
      cmData.evaluated_records,
    ]);
    const csv = [header.join(","), ...rows.map((r) => r.join(","))].join("\n");
    const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "fasttext_classification_report.csv";
    a.click();
    URL.revokeObjectURL(url);
  }

  const pngHref =
    matrixMode === "counts"
      ? "/evaluation/fasttext_confusion_matrix.png"
      : "/evaluation/fasttext_normalized_matrix.png";

  return (
    <div className="model-performance-page">
      <div className="dashboard-heading">
        <div>
          <span className="eyebrow">OFFLINE HELD-OUT MODEL EVALUATION</span>
          <h2>Model Performance &amp; Evaluation</h2>
          <p>
            Understand how TicketRouter classifies customer support tickets
            using held-out evaluation data.
          </p>
        </div>

        <div className="eval-badge-pill">
          <ShieldCheck size={16} />
          <span>Offline Held-Out Evaluation (N = {cmData.evaluated_records.toLocaleString()})</span>
        </div>
      </div>

      {/* Section 1: Performance Overview */}
      <div className="eval-metrics-grid">
        <KpiCard
          title="Test Accuracy"
          value={fmtPct(overall.accuracy)}
          subtitle="Held-out raw top-1 accuracy"
          icon={Target}
        />
        <KpiCard
          title="Macro F1-Score"
          value={fmtPct(overall.macro_f1)}
          subtitle="Unweighted mean across 6 queues"
          icon={Activity}
        />
        <KpiCard
          title="Macro Precision"
          value={fmtPct(overall.macro_precision)}
          subtitle="Average class precision"
          icon={Gauge}
        />
        <KpiCard
          title="Macro Recall"
          value={fmtPct(overall.macro_recall)}
          subtitle="Average class recall"
          icon={Layers}
        />
        <KpiCard
          title="Test Samples"
          value={cmData.evaluated_records.toLocaleString()}
          subtitle="20% stratified held-out split"
          icon={Database}
        />
        <KpiCard
          title="Support Queues"
          value={cmData.num_classes}
          subtitle="English customer ticket classes"
          icon={Layers}
        />
        <KpiCard
          title="Correct Predictions"
          value={overall.correct_predictions.toLocaleString()}
          subtitle="Diagonal matrix sum"
          icon={CheckCircle2}
        />
        <KpiCard
          title="Incorrect Predictions"
          value={overall.incorrect_predictions.toLocaleString()}
          subtitle="Off-diagonal errors"
          icon={XCircle}
        />
      </div>

      {thresholdInfo && (
        <div className="threshold-banner">
          <Info size={18} />
          <div>
            <strong>Confidence Threshold Impact ({thresholdInfo.threshold.toFixed(2)} Manual Review Rule):</strong>{" "}
            <span>
              In live FastAPI serving, tickets with confidence &ge; 0.60 ({thresholdInfo.auto_routed_count.toLocaleString()} /{" "}
              {thresholdInfo.total_samples.toLocaleString()}, {thresholdInfo.auto_routed_percent}%) auto-route at{" "}
              <b>{fmtPct(thresholdInfo.auto_routed_accuracy)}</b> accuracy, while uncertain predictions ({thresholdInfo.manual_review_count.toLocaleString()},{" "}
              {thresholdInfo.manual_review_percent}%, raw accuracy {fmtPct(thresholdInfo.manual_review_raw_accuracy)}) safely divert to{" "}
              <b>Manual Review</b>. The matrix below evaluates raw top-1 predictions across all {cmData.evaluated_records.toLocaleString()} test tickets.
            </span>
          </div>
        </div>
      )}

      {/* Section 2: Interactive 6x6 Confusion Matrix */}
      <section className="content-card">
        <div className="cm-toolbar">
          <div>
            <h3>Interactive 6 &times; 6 Confusion Matrix</h3>
            <p>
              Actual support queues on the vertical axis vs predicted queues on the
              horizontal axis. Hover or tap any cell to inspect exact counts and row rates.
            </p>
          </div>

          <div className="cm-controls">
            <select
              aria-label="Select evaluated model"
              className="cm-model-select"
              value={selectedModelId}
              onChange={(e) => setSelectedModelId(e.target.value)}
            >
              <option value="fasttext">PyTorch FastText (EmbeddingBag)</option>
              <option value="baseline" disabled>
                TF-IDF + Logistic Regression (Matrix Unavailable)
              </option>
            </select>

            <div className="cm-toggle-group" role="group" aria-label="Confusion matrix view mode">
              <button
                type="button"
                className={matrixMode === "counts" ? "active" : ""}
                onClick={() => setMatrixMode("counts")}
              >
                Counts
              </button>
              <button
                type="button"
                className={matrixMode === "normalized" ? "active" : ""}
                onClick={() => setMatrixMode("normalized")}
              >
                Percentages (%)
              </button>
            </div>
          </div>
        </div>

        <div className="cm-actions-row">
          <div className="cm-legend">
            <span>Low</span>
            <div className="cm-legend-bar" />
            <span>{matrixMode === "counts" ? `${maxVal} tickets` : "100% of actual"}</span>
            <span className="cm-diag-chip">Diagonal = Correct Predictions</span>
          </div>

          <div className="cm-downloads">
            <a href={pngHref} download className="eval-btn" title="Download high-resolution confusion matrix image">
              <Download size={14} /> Confusion Matrix (PNG)
            </a>
            <button type="button" onClick={downloadClassificationCsv} className="eval-btn" title="Download per-category classification report CSV">
              <Download size={14} /> Classification Report (CSV)
            </button>
            <button type="button" onClick={downloadAggregateResults} className="eval-btn" title="Download aggregate evaluation results JSON">
              <Download size={14} /> Aggregate Results (JSON)
            </button>
          </div>
        </div>

        <div className="cm-axis-note">Predicted Support Queue &rarr;</div>
        <div className="cm-matrix-scroll">
          <table className="cm-grid-table" aria-label="6 by 6 Confusion Matrix">
            <thead>
              <tr>
                <th className="cm-corner-cell">Actual &darr; / Predicted &rarr;</th>
                {labels.map((lbl) => (
                  <th key={lbl} scope="col" title={lbl}>
                    {lbl}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {labels.map((actualLbl, i) => {
                const rowSupport = rawMatrix[i].reduce((a, b) => a + b, 0);
                return (
                  <tr key={actualLbl}>
                    <th scope="row" className="cm-row-header" title={`${actualLbl} (Support: ${rowSupport})`}>
                      <span>{actualLbl}</span>
                      <small>n = {rowSupport}</small>
                    </th>
                    {labels.map((predLbl, j) => {
                      const rawCount = rawMatrix[i][j];
                      const normPct = normMatrix[i][j];
                      const val = activeMatrix[i][j];
                      const isDiag = i === j;
                      const style = getHeatmapColors(val, maxVal, isDiag);
                      const isSelected =
                        activeCell && activeCell.i === i && activeCell.j === j;
                      return (
                        <td
                          key={predLbl}
                          style={style}
                          tabIndex={0}
                          className={`cm-cell ${isDiag ? "cm-cell-diag" : ""} ${
                            isSelected ? "cm-cell-active" : ""
                          }`}
                          title={`Actual: ${actualLbl} | Predicted: ${predLbl} | Count: ${rawCount} (${(
                            normPct * 100
                          ).toFixed(2)}% of actual)`}
                          onMouseEnter={() =>
                            setActiveCell({
                              i,
                              j,
                              actualLbl,
                              predLbl,
                              rawCount,
                              normPct,
                              rowSupport,
                              isDiag,
                            })
                          }
                          onFocus={() =>
                            setActiveCell({
                              i,
                              j,
                              actualLbl,
                              predLbl,
                              rawCount,
                              normPct,
                              rowSupport,
                              isDiag,
                            })
                          }
                          onClick={() =>
                            setActiveCell({
                              i,
                              j,
                              actualLbl,
                              predLbl,
                              rawCount,
                              normPct,
                              rowSupport,
                              isDiag,
                            })
                          }
                        >
                          <div className="cm-cell-main">
                            {matrixMode === "counts"
                              ? rawCount
                              : `${(normPct * 100).toFixed(1)}%`}
                          </div>
                          <div className="cm-cell-sub">
                            {matrixMode === "counts"
                              ? `${(normPct * 100).toFixed(1)}%`
                              : `${rawCount} tkt`}
                          </div>
                        </td>
                      );
                    })}
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        <div className="cm-inspector" aria-live="polite">
          {activeCell ? (
            <div className="cm-inspector-fields">
              <span className={`cm-status-pill ${activeCell.isDiag ? "ok" : "err"}`}>
                {activeCell.isDiag ? "Diagonal (Correct)" : "Off-Diagonal (Incorrect)"}
              </span>
              <span>
                Actual category: <b>{activeCell.actualLbl}</b>
              </span>
              <span>
                Predicted category: <b>{activeCell.predLbl}</b>
              </span>
              <span>
                Number of tickets: <b>{activeCell.rawCount.toLocaleString()}</b>
              </span>
              <span>
                Percentage: <b>{(activeCell.normPct * 100).toFixed(2)}%</b>
              </span>
            </div>
          ) : (
            <span className="cm-inspector-hint">
              Hover or tap any matrix cell to view: Actual category, Predicted category, Number of tickets, and Percentage.
            </span>
          )}
        </div>
      </section>

      {/* Section 3: Class-Wise Performance */}
      <div className="eval-two-col">
        <section className="content-card">
          <div className="card-heading">
            <div>
              <h3>Class-Wise Classification Metrics</h3>
              <p>Precision, recall, F1-score, and held-out test support by queue</p>
            </div>
            <span className="card-tag">6 queues</span>
          </div>

          <div className="table-scroll">
            <table className="ticket-table">
              <thead>
                <tr>
                  <th>Category</th>
                  <th>Precision</th>
                  <th>Recall</th>
                  <th>F1-Score</th>
                  <th>Test Samples</th>
                </tr>
              </thead>
              <tbody>
                {cmData.per_class.map((row) => (
                  <tr key={row.queue}>
                    <td>
                      <strong>{row.queue}</strong>
                    </td>
                    <td>{fmtPct(row.precision)}</td>
                    <td>{fmtPct(row.recall)}</td>
                    <td>
                      <span
                        className={`priority ${
                          row.f1_score >= 0.6
                            ? "priority-low"
                            : row.f1_score >= 0.45
                            ? "priority-medium"
                            : "priority-high"
                        }`}
                      >
                        {fmtPct(row.f1_score)}
                      </span>
                    </td>
                    <td>{row.support.toLocaleString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        <section className="content-card">
          <div className="card-heading">
            <div>
              <h3>Per-Queue Precision, Recall &amp; F1 (%)</h3>
              <p>Comparing strengths and class-imbalance effects across queues</p>
            </div>
          </div>

          <div className="eval-chart-box">
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={classChartData} margin={{ top: 10, right: 12, left: -12, bottom: 20 }}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="name" tick={{ fontSize: 11 }} interval={0} angle={-15} textAnchor="end" />
                <YAxis domain={[0, 100]} unit="%" tick={{ fontSize: 11 }} />
                <Tooltip formatter={(v) => `${v}%`} />
                <Legend verticalAlign="top" height={32} />
                <Bar dataKey="Precision" fill="#3b82f6" radius={[4, 4, 0, 0]} />
                <Bar dataKey="Recall" fill="#6366f1" radius={[4, 4, 0, 0]} />
                <Bar dataKey="F1-Score" fill="#10b981" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
      </div>

      {/* Section 4 & 5: Baseline vs FastText + Top Confused Pairs */}
      <div className="eval-two-col">
        <section className="content-card">
          <div className="card-heading">
            <div>
              <h3>Baseline vs FastText Comparison</h3>
              <p>Held-out test comparison ({cmData.evaluated_records.toLocaleString()} tickets)</p>
            </div>
            <span className="card-tag">MLflow Verified</span>
          </div>

          <div className="eval-chart-box-sm">
            <ResponsiveContainer width="100%" height={230}>
              <BarChart data={modelComparisonChart} margin={{ top: 8, right: 16, left: -10, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} />
                <XAxis dataKey="metric" tick={{ fontSize: 12 }} />
                <YAxis domain={[0, 70]} unit="%" tick={{ fontSize: 11 }} />
                <Tooltip formatter={(v) => `${v}%`} />
                <Legend verticalAlign="top" height={32} />
                <Bar dataKey="Baseline" name="TF-IDF + LogReg" fill="#94a3b8" radius={[5, 5, 0, 0]} />
                <Bar dataKey="FastText" name="PyTorch FastText" fill="#4268d5" radius={[5, 5, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <p className="eval-note">
            The baseline model has slightly higher accuracy (<b>55.86%</b> vs <b>55.25%</b>).
            FastText has better average F1-score across the six categories (<b>53.31%</b> macro F1
            vs <b>49.57%</b>). Serialized TF-IDF baseline artifacts were not saved during training,
            so only the PyTorch FastText confusion matrix is shown above.
          </p>
        </section>

        <section className="content-card">
          <div className="card-heading">
            <div>
              <h3>Error Analysis — Most Confused Queue Pairs</h3>
              <p>
                Total incorrect predictions: {overall.incorrect_predictions.toLocaleString()} of{" "}
                {cmData.evaluated_records.toLocaleString()} test tickets
              </p>
            </div>
            <span className="card-tag">Off-diagonal</span>
          </div>

          <div className="table-scroll">
            <table className="ticket-table">
              <thead>
                <tr>
                  <th>Actual Queue</th>
                  <th>Predicted Queue</th>
                  <th>Count</th>
                  <th>% of Actual</th>
                </tr>
              </thead>
              <tbody>
                {cmData.top_confused_pairs.slice(0, 6).map((pair) => (
                  <tr key={`${pair.actual_queue}-${pair.predicted_queue}`}>
                    <td><strong>{pair.actual_queue}</strong></td>
                    <td>{pair.predicted_queue}</td>
                    <td>{pair.count}</td>
                    <td>{pair.percent_of_actual.toFixed(1)}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <p className="eval-note">
            <AlertTriangle size={14} className="inline-icon" />{" "}
            <strong>Observed Confusions:</strong> Out of{" "}
            <b>{overall.incorrect_predictions.toLocaleString()}</b> incorrect predictions, the most
            frequent misclassifications in the held-out test split are{" "}
            <i>Product Support</i> predicted as <i>Technical Support</i> (<b>283</b>),{" "}
            <i>IT Support</i> predicted as <i>Technical Support</i> (<b>215</b>),{" "}
            <i>Technical Support</i> predicted as <i>Product Support</i> (<b>184</b>), and{" "}
            <i>Customer Service</i> predicted as <i>Technical Support</i> (<b>173</b>).
          </p>
        </section>
      </div>

      {/* Section 6: Simple Educational Explanation & Evaluation Provenance */}
      <section className="content-card">
        <div className="card-heading">
          <div>
            <h3>How to Read This Page &amp; Evaluation Provenance</h3>
            <p>Simple guide to confusion matrices and artifact provenance</p>
          </div>
          <span className="card-tag">Offline Test Evaluation</span>
        </div>

        <div className="edu-box">
          <ul>
            <li>A confusion matrix shows where the model predicts correctly and where it makes mistakes.</li>
            <li>Numbers on the diagonal represent correct predictions.</li>
            <li>Numbers outside the diagonal represent incorrect predictions.</li>
          </ul>
        </div>

        <div className="provenance-grid">
          <div>
            <b>Model Architecture</b>
            <span>{cmData.model_name} (Best Epoch {overall.best_epoch}, Val Macro-F1 {fmtPct(overall.best_val_macro_f1)})</span>
          </div>
          <div>
            <b>MLflow Run ID / Version</b>
            <span className="mono-text">{cmData.model_run_id}</span>
          </div>
          <div>
            <b>Evaluation Dataset</b>
            <span>{cmData.dataset_name} ({cmData.dataset_split})</span>
          </div>
          <div>
            <b>Test Sample Count</b>
            <span>{cmData.evaluated_records.toLocaleString()} tickets ({cmData.num_classes} queues)</span>
          </div>
          <div>
            <b>Classification Report JSON</b>
            <span>{Object.keys(reportData.classification_report).length - 3} categories verified</span>
          </div>
          <div>
            <b>Serving Inference Speed</b>
            <span>Median {thresholdInfo?.median_latency_ms} ms · p95 {thresholdInfo?.p95_latency_ms} ms (CPU)</span>
          </div>
        </div>

        <div className="limitations-box">
          <strong>Offline Evaluation Notice &amp; Scope:</strong>
          <ul>
            <li>
              This page shows offline test evaluation on 4,257 held-out labeled tickets — not live production accuracy.
            </li>
            <li>
              Live monitoring runs separately with Evidently AI on input text length, word count, and predicted queue distributions.
            </li>
            <li>
              Download options include zero raw customer ticket text or private user details.
            </li>
          </ul>
        </div>
      </section>
    </div>
  );
}
