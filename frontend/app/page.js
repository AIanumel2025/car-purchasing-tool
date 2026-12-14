"use client"
import { useState } from "react";
import CarForm from "./CarForm";
import PurchaseTab from "./PurchaseTab";
import RunningTab from "./RunningTab";
import SornTab from "./SornTab";
import DocumentsTab from "./DocumentsTab";

export default function Home() {
  const [activeTab, setActiveTab] = useState("purchase");

  // the car is kept here so the Purchase and Running costs tabs share it
  const [car, setCar] = useState({
    make: "Ford",
    model: "Fiesta",
    price: "9000",
    list_price: "",
    condition: "used",
    registration_date: "2019-05-01",
    purchase_date: "",
    fuel_type: "petrol",
    co2: "110",
    engine_cc: "1000",
  });

  return (
    <main>
      <h1>Buying a car in the UK</h1>
      <button onClick={() => setActiveTab("purchase")}>Purchase</button>
      <button onClick={() => setActiveTab("running")}>Running costs</button>
      <button onClick={() => setActiveTab("sorn")}>SORN</button>
      <button onClick={() => setActiveTab("documents")}>Documents and checks</button>

      {(activeTab === "purchase" || activeTab === "running") && <CarForm car={car} setCar={setCar}/>}

      {activeTab === "purchase" && <PurchaseTab car={car}/>}
      {activeTab === "running" && <RunningTab car={car}/>}
      {activeTab === "sorn" && <SornTab/>}
      {activeTab === "documents" && <DocumentsTab/>}
    </main>
  );
}
