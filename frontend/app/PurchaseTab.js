"use client"
import { useState } from "react";
import { Field, SourceLink, formatMoney, fetchTable } from "./helpers";

export default function PurchaseTab({ car }) {
  const [seller, setSeller] = useState("dealer");
  const [budget, setBudget] = useState("12000");
  const [adminFee, setAdminFee] = useState("0");
  const [deliveryFee, setDeliveryFee] = useState("0");
  const [buyerPremium, setBuyerPremium] = useState("0");
  const [historyCheck, setHistoryCheck] = useState("20");

  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  async function calculate() {
    const answer = await fetchTable("/api/purchase-table/", {
      ...car,
      seller: seller,
      budget: budget,
      admin_fee: adminFee,
      delivery_fee: deliveryFee,
      buyer_premium_percent: buyerPremium,
      history_check: historyCheck,
    });
    setError(answer.error);
    setResult(answer.result);
  }

  return (
    <div>
      <h2>Who you buy from, and your budget</h2>
      <div className="fields">
        <div className="field">
          <label>Seller</label>
          <select value={seller} onChange={(event) => setSeller(event.target.value)}>
            <option value="dealer">Dealer (showroom)</option>
            <option value="online_dealer">Online dealer</option>
            <option value="private">Private seller</option>
            <option value="auction">Auction</option>
          </select>
        </div>

        <Field label="Budget for buying (£)" value={budget} onChange={setBudget}/>

        {(seller === "dealer" || seller === "online_dealer") && (
          <Field label="Dealer admin fee (£)" value={adminFee} onChange={setAdminFee}/>
        )}
        {seller === "online_dealer" && (
          <Field label="Delivery fee (£)" value={deliveryFee} onChange={setDeliveryFee}/>
        )}
        {seller === "auction" && (
          <Field label="Buyer's premium (%)" value={buyerPremium} onChange={setBuyerPremium} hint="From the auction terms"/>
        )}
        {(seller === "private" || seller === "auction") && (
          <Field label="Vehicle history check (£)" value={historyCheck} onChange={setHistoryCheck}
            hint="Checks for outstanding finance, theft and write-offs"/>
        )}
      </div>

      <button onClick={calculate}>Calculate</button>
      {error && <p className="over">{error}</p>}

      {result && (
        <div>
          <table>
            <thead>
              <tr>
                <th>Cost when you buy</th>
                <th>Amount</th>
                <th>Source</th>
              </tr>
            </thead>
            <tbody>
              {result.lines.map((line, index) => (
                <tr key={index}>
                  <td>{line.name}</td>
                  <td>{formatMoney(line.amount)}</td>
                  <td><SourceLink source={line.source}/></td>
                </tr>
              ))}
            </tbody>
            <tfoot>
              <tr>
                <td>Total to pay</td>
                <td>{formatMoney(result.total)}</td>
                <td></td>
              </tr>
              <tr>
                <td>Your budget</td>
                <td>{formatMoney(result.budget)}</td>
                <td></td>
              </tr>
              <tr>
                <td>Left in budget</td>
                <td className={result.within_budget ? "ok" : "over"}>{formatMoney(result.left_in_budget)}</td>
                <td></td>
              </tr>
            </tfoot>
          </table>

          <p className={result.within_budget ? "ok" : "over"}>
            {result.within_budget ? "This car fits your budget." : "This car is over your budget."}{" "}
            The highest price you could pay for a car like this is {formatMoney(result.highest_price_in_budget)}.
          </p>

          <h2>Buying from: {result.inputs.seller_label}</h2>
          <ul>
            {result.notes.map((note, index) => (
              <li key={index}>{note.text} <SourceLink source={note.source}/></li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
