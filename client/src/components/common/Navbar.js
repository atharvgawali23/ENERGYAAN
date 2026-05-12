import React from 'react';

const Navbar = () => {
  return (
    <nav className=\"navbar\">
      <div className=\"container\">
        <h1 className=\"logo\">EnerGyaan</h1>
        <ul className=\"nav-menu\">
          <li><a href=\"/\">Dashboard</a></li>
          <li><a href=\"/history\">History</a></li>
          <li><a href=\"/logout\">Logout</a></li>
        </ul>
      </div>
    </nav>
  );
};

export default Navbar;
