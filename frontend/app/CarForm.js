"use client"
import { Field } from "./helpers";

// The car details are shared by the Purchase and Running costs tabs,
// so they live in page.js and are passed in here.

export default function CarForm({ car, setCar }) {
  function update(key, value) {
    setCar({ ...car, [key]: value });
  }

  return (
    <section>
      <h2>The car</h2>
      <div className="fields">
        <Field label="Make" value={car.make} onChange={(v) => update("make", v)}/>
        <Field label="Model" value={car.model} onChange={(v) => update("model", v)}/>
        <Field label="Price (£)" value={car.price} onChange={(v) => update("price", v)}/>
        <Field label="List price when new (£)" value={car.list_price} onChange={(v) => update("list_price", v)}
          hint="Decides the expensive car supplement. Blank = same as price"/>

        <div className="field">
          <label>New or used</label>
          <select value={car.condition} onChange={(event) => update("condition", event.target.value)}>
            <option value="used">Used</option>
            <option value="new">New</option>
          </select>
        </div>

        {car.condition === "used" && (
          <Field label="Date of first registration" value={car.registration_date}
            onChange={(v) => update("registration_date", v)} hint="YYYY-MM-DD, shown on the V5C logbook"/>
        )}

        <Field label="Purchase date" value={car.purchase_date} onChange={(v) => update("purchase_date", v)}
          hint="YYYY-MM-DD, blank = today"/>

        <div className="field">
          <label>Fuel</label>
          <select value={car.fuel_type} onChange={(event) => update("fuel_type", event.target.value)}>
            <option value="petrol">Petrol</option>
            <option value="diesel">Diesel</option>
            <option value="hybrid">Hybrid</option>
            <option value="electric">Electric</option>
          </select>
        </div>

        {car.fuel_type !== "electric" && (
          <Field label="CO2 (g/km)" value={car.co2} onChange={(v) => update("co2", v)} hint="On the V5C or the DVLA vehicle enquiry"/>
        )}

        <Field label="Engine size (cc)" value={car.engine_cc} onChange={(v) => update("engine_cc", v)}
          hint="Only used for cars registered before March 2001"/>
      </div>
    </section>
  );
}
