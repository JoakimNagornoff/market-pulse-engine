function Header({ onRefresh }) {
  return (
    <header className="header">
      <div>
        <h1>Market Pulse</h1>
        <p>Crypto, stocks & financial news</p>
      </div>

      <button className="refresh-button" onClick={onRefresh}>
        Refresh
      </button>
    </header>
  );
}

export default Header;
