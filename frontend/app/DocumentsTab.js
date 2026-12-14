"use client"
import { SourceLink } from "./helpers";

// What you need before, during and after buying, with the official source for each point

const requirements = [
  {title: "Before you drive the car away",
    points: [
      {text: "A valid driving licence for cars (category B). A provisional licence holder may buy a car but must drive with a qualified supervisor and L plates.",
        source: "https://www.gov.uk/legal-obligations-drivers-riders"},
      {text: "If you have a licence from outside Great Britain, check whether you can drive on it and for how long.",
        source: "https://www.gov.uk/driving-nongb-licence"},
      {text: "Insurance in your name, at least third party, starting before you drive. Insurers ask for your licence details and claims history.",
        source: "https://www.gov.uk/vehicle-insurance"},
      {text: "Vehicle tax in your name. Use the 12 digit reference on the green new keeper slip (V5C/2). Tax does not transfer from the seller.",
        source: "https://www.gov.uk/vehicle-tax"},
      {text: "A valid MOT certificate if the car is 3 or more years old. It must be valid when the tax starts.",
        source: "https://www.gov.uk/getting-an-mot"},
    ]},
  {title: "Documents to get from the seller",
    points: [
      {text: "The V5C logbook. The seller tells DVLA about the sale and gives you the green new keeper slip. Your new V5C arrives by post.",
        source: "https://www.gov.uk/vehicle-registration/new-and-used-vehicles"},
      {text: "A receipt or invoice showing the price, date, car registration and the seller's details.",
        source: "https://www.gov.uk/checks-when-buying-a-used-car"},
      {text: "Service history, spare keys and the locking wheel nut, if it has one.",
        source: "https://www.gov.uk/checks-when-buying-a-used-car"},
    ]},
  {title: "Checks before you pay (free government services)",
    points: [
      {text: "DVLA vehicle enquiry: confirms the make, colour, CO2, date of first registration and tax status. Use it to fill in the car form.",
        source: "https://vehicleenquiry.service.gov.uk/"},
      {text: "MOT history: past results, failures, advisories and recorded mileage.",
        source: "https://www.gov.uk/check-mot-history"},
      {text: "Check the V5C is genuine and matches the seller's address and the car's VIN.",
        source: "https://www.gov.uk/checks-when-buying-a-used-car"},
    ]},
  {title: "If you buy on finance",
    points: [
      {text: "Lenders ask for proof of identity and address and run a credit check. Under hire purchase you do not own the car until the last payment.",
        source: "https://www.gov.uk/checks-when-buying-a-used-car"},
    ]},
];

export default function DocumentsTab() {
  return (
    <div>
      {requirements.map((item) => (
        <section key={item.title}>
          <h3>{item.title}</h3>
          <ul style={{ paddingLeft: "1.5rem" }}>
            {item.points.map((point, index) => (
              <li key={index}>{point.text} <SourceLink source={point.source}/></li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
