import React, { useState } from 'react';
import VisualSearch from '../components/VisualSearch';
import SearchFilters from '../components/SearchFilters';

const SearchPage = () => {
  const [results, setResults] = useState([]);

  return (
    <div>
      <VisualSearch />
      <SearchFilters onResults={setResults} />
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {results.map((result, index) => (
          <div key={index} className="border p-4">
            <img src={result.image} alt={result.name} className="w-full h-48 object-cover" />
            <h3>{result.name}</h3>
          </div>
        ))}
      </div>
    </div>
  );
};

export default SearchPage;