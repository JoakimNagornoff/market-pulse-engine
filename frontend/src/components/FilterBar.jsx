function FilterBar({ selectedCategory, onCategoryChange }) {
  const categories = ["All", "Crypto", "Stocks", "AI", "Macro"];

  return (
    <div className="filter-bar">
      {categories.map((category) => (
        <button
          key={category}
          className={selectedCategory === category ? "active" : ""}
          onClick={() => onCategoryChange(category)}
        >
          {category}
        </button>
      ))}
    </div>
  );
}

export default FilterBar;
