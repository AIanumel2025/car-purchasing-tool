"use client"
import { useState } from "react";
import { Field, SourceLink, formatMoney, fetchTable } from "./helpers";

export default function RunningTab({ car }) {
  const [years, setYears] = useState("3");
  const [annualBudget, setAnnualBudget] = useState("2500");
  const [annualMiles, setAnnualMiles] = useState("7000");
  const [mpg, setMpg] = useState("50");
  const [fuelPrice, setFuelPrice] = useState("135");
  const [milesPerKwh, setMilesPerKwh] = useState("3.5");
  const [electricityPrice, setElectricityPrice] = useState("32.69");
  const [insurance, setInsurance] = useState("700");
  const [servicing, setServicing] = useState("250");
  const [tyres, setTyres] = useState("120");
  const [breakdown, setBreakdown] = useState("60");
  const [parking, setParking] = useState("0");
  const [ulezDays, setUlezDays] = useState("0");
  const [congestionDays, setCongestionDays] = useState("0");
  const [other, setOther] = useState("0");

  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const electric = car.fuel_type === "electric";

  async function calculate() {
    const answer = await fetchTable("/api/running-table/", {
      ...car,
      years: years,
      annual_budget: annualBudget,
      annual_miles: annualMiles,
      mpg: mpg,
      fuel_price: fuelPrice,
      miles_per_kwh: milesPerKwh,
      electricity_price: electricityPrice,
      insurance: insurance,
      servicing: servicing,
      tyres: tyres,
      breakdown: breakdown,
      parking: parking,
      ulez_days: ulezDays,
      congestion_days: congestionDays,
      other: other,
    });
    setError(answer.error);
    setResult(answer.result);
  }

  return (
    <div>
      <h2>How you will use the car</h2>
      <div className="fields">
        <div className="field">
          <label>Years you will keep it</label>
          <select value={years} onChange={(event) => setYears(event.target.value)}>
            {["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"].map((y) => <option key={y} value={y}>{y}</option>)}
          </select>
        </div>
        <Field label="Yearly running budget (£)" value={annualBudget} onChange={setAnnualBudget}/>
        <Field label="Miles a year" value={annualMiles} onChange={setAnnualMiles}/>

        {electric ? (
          <>
            <Field label="Miles per kWh" value={milesPerKwh} onChange={setMilesPerKwh}/>
            <Field label="Electricity (pence per kWh)" value={electricityPrice} onChange={setElectricityPrice}
              hint="Default is the Ofgem price cap, Jan to Mar 2027"/>
          </>
        ) : (
          <>
            <Field label="Miles per gallon" value={mpg} onChange={setMpg}/>
            <Field label="Pump price (pence per litre)" value={fuelPrice} onChange={setFuelPrice}
              hint="Enter today's price at your local station"/>
          </>
        )}

        <Field label="Insurance per year (£)" value={insurance} onChange={setInsurance} hint="Use a real quote"/>
        <Field label="Servicing and repairs per year (£)" value={servicing} onChange={setServicing}/>
        <Field label="Tyres per year (£)" value={tyres} onChange={setTyres}/>
        <Field label="Breakdown cover per year (£)" value={breakdown} onChange={setBreakdown}/>
        <Field label="Parking and permits per year (£)" value={parking} onChange={setParking}/>
        <Field label="Days a year in London's ULEZ" value={ulezDays} onChange={setUlezDays}/>
        <Field label="Days a year in the Congestion Charge zone" value={congestionDays} onChange={setCongestionDays}/>
        <Field label="Other per year (£)" value={other} onChange={setOther}/>
      </div>

      <button onClick={calculate}>Calculate</button>
      {error && <p className="over">{error}</p>}

      {result && (
        <div>
          <table>
            <thead>
              <tr>
                <th>Cost</th>
                {result.yearly_results.map((y) => <th key={y.year}>Year {y.year}</th>)}
                <th>Total</th>
                <th>Source</th>
              </tr>
            </thead>
            <tbody>
              {result.rows.map((row) => (
                <tr key={row.key}>
                  <td>{row.label}{row.mandatory && " *"}</td>
                  {result.yearly_results.map((y) => <td key={y.year}>{formatMoney(y.amounts[row.key])}</td>)}
                  <td>{formatMoney(result.totals[row.key])}</td>
                  <td><SourceLink source={row.source}/></td>
                </tr>
              ))}
            </tbody>
            <tfoot>
              <tr>
                <td>Total per year</td>
                {result.yearly_results.map((y) => (
                  <td key={y.year} className={y.within_budget ? "ok" : "over"}>{formatMoney(y.total)}</td>
                ))}
                <td>{formatMoney(result.grand_total)}</td>
                <td></td>
              </tr>
              <tr>
                <td>Per month</td>
                {result.yearly_results.map((y) => <td key={y.year}>{formatMoney(y.monthly)}</td>)}
                <td></td>
                <td></td>
              </tr>
            </tfoot>
          </table>
          <p><small>* required by law. Green years fit your yearly budget of {formatMoney(result.annual_budget)}, red years do not.</small></p>

          <h2>Vehicle tax each year</h2>
          <ul>
            {result.yearly_results.map((y) => (
              <li key={y.year}>Year {y.year} (from {y.starts}): {y.tax_detail}</li>
            ))}
            <li>{result.ulez_compliant ? "This car should meet the ULEZ standard." : "This car probably does not meet the ULEZ standard."}</li>
          </ul>

          <h2>Assumptions</h2>
          <ul>
            {result.assumptions.map((item, index) => (
              <li key={index}>{item.value} <SourceLink source={item.source}/></li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
