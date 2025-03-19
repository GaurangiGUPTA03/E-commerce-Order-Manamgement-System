import React from 'react';
import { useState } from 'react';
import Dashboard from './components/Dashboard';


function App() {
  const [count, setCount] = useState(0);

  return (
    <div>
      {/* Dashboard section */}
      <Dashboard />
    </div>
  );
}

export default App;
