"use client"
import { useState } from "react";
import { Field, SourceLink, formatMoney, fetchTable } from "./helpers";

export default function SornTab() {
  const [annualTax, setAnnualTax] = useState("200");
  const [annualInsurance, setAnnualInsurance] = useState("700");
  const [monthsLeft, setMonthsLeft] = useState("0");
  const [monthsOffRoad, setMonthsOffRoad] = useState("6");

  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  async function calculate() {
    const answer = await fetchTable("/api/sorn-table/", {
      annual_tax: annualTax,
      annual_insurance: annualInsurance,
      full_months_left: monthsLeft,
      months_off_road: monthsOffRoad,
    });
    setError(answer.error);
    setResult(answer.result);
  }

  return (
    <div>
      <h2>Taking the car off the road (SORN)</h2>
      <div className="fields">
        <Field label="Vehicle tax per year (£)" value={annualTax} onChange={setAnnualTax} hint="See the Running costs tab"/>
        <Field label="Insurance per year (£)" value={annualInsurance} onChange={setAnnualInsurance}/>
        <Field label="Full months of tax left" value={monthsLeft} onChange={setMonthsLeft} hint="0 to 11"/>
        <Field label="Months off the road" value={monthsOffRoad} onChange={setMonthsOffRoad}/>
      </div>

      <button onClick={calculate}>Calculate</button>
      {error && <p className="over">{error}</p>}

      {result && (
        <table>
          <thead>
            <tr>
              <th></th>
              <th>Amount</th>
              <th>Source</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Cost of making a SORN</td>
              <td>{formatMoney(result.sorn_fee.value)}</td>
              <td><SourceLink source={result.sorn_fee.source}/></td>
            </tr>
            <tr>
              <td>Vehicle tax refund paid to you</td>
              <td>{formatMoney(result.refund.value)}</td>
              <td><SourceLink source={result.refund.source}/></td>
            </tr>
            {result.savings.map((line, index) => (
              <tr key={index}>
                <td>{line.name}</td>
                <td>{formatMoney(line.amount)}</td>
                <td><SourceLink source={line.source}/></td>
              </tr>
            ))}
            {result.penalties.map((line, index) => (
              <tr key={"p" + index}>
                <td>Fine: {line.name}</td>
                <td className="over">{formatMoney(line.amount)}</td>
                <td><SourceLink source={line.source}/></td>
              </tr>
            ))}
          </tbody>
          <tfoot>
            <tr>
              <td>Total saved while off the road</td>
              <td className="ok">{formatMoney(result.total_saved)}</td>
              <td></td>
            </tr>
          </tfoot>
        </table>
      )}

      {result && (
        <section>
          <h2>SORN rules</h2>
          <ul>
            {result.rules.map((rule, index) => (
              <li key={index}>{rule.text} <SourceLink source={rule.source}/></li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
