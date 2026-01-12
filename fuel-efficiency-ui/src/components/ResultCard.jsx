export default function ResultCard({ result }) {
  const badgeClass =
    result.category.includes("Efficient")
      ? "badge good"
      : result.category.includes("Average")
      ? "badge avg"
      : "badge bad";

  return (
    <div className="card" style={{ marginTop: "30px" }}>
      <span className={badgeClass}>{result.category}</span>
      <div className="score">{result.score}</div>

      <h3>Suggestions</h3>
      <ul>
        {result.suggestions.map((s, i) => (
          <li key={i}>{s}</li>
        ))}
      </ul>
    </div>
  );
}
