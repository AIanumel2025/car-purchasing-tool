import "./globals.css";

export const metadata = {
  title: "UK car purchasing tool",
  description: "The full cost of buying and running a car in the UK, with sources",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en-GB">
      <body>{children}</body>
    </html>
  );
}
