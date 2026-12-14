// Small pieces every tab uses

export function formatMoney(value) {
  if (value === undefined || value === null) {
    return "";
  }
  return "£" + Number(value).toLocaleString("en-GB", {minimumFractionDigits: 2, maximumFractionDigits: 2});
}

export function SourceLink({ source }) {
  if (source.startsWith("http")) {
    return <a href={source} target="_blank" rel="noopener noreferrer">Source</a>;
  }
  return <span>({source})</span>;
}

// One labelled input box, with an optional hint underneath
export function Field({ label, value, onChange, hint }) {
  return (
    <div className="field">
      <label>{label}</label>
      <input value={value} onChange={(event) => onChange(event.target.value)}/>
      {hint && <small style={{ display: "block" }}>{hint}</small>}
    </div>
  );
}

// Calls one of the Django endpoints and hands back either the body or an error message
export async function fetchTable(url, params) {
  try {
    const response = await fetch(url + "?" + new URLSearchParams(params).toString());
    const body = await response.json();
    if (!response.ok) {
      return { error: body.error, result: null };
    }
    return { error: "", result: body };
  } catch {
    return { error: "Can not reach the server", result: null };
  }
}
