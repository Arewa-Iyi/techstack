import React from 'react';
import './Socials.css'; // We'll create this file for styling

const Socials: React.FC = () => {
  const colors = ['#fb7185', '#6566F1', '#5d2158', '#062e2d'];
  const socialTag = '@techstackconf2026';
  const font = 'Inter';

  return (
    <div className="socials-container">
      <h1>TechStack Social Kit</h1>

      <div className="socials-section">
        <h2>Logo</h2>
        <img src="/public/logo.png" className="logo" alt="TechStack Logo" />
        <p>Ensure to use the official logo for all branding materials.</p>
      </div>

      <div className="socials-section">
        <h2>Social Tag</h2>
        <p className="social-tag">{socialTag}</p>
        <p>Use this tag consistently across all social media platforms.</p>
      </div>

      <div className="socials-section">
        <h2>Brand Colors</h2>
        <div className="color-palette">
          {colors.map((color, index) => (
            <div key={index} className="color-swatch" style={{ backgroundColor: color }}>
              <span>{color}</span>
            </div>
          ))}
        </div>
        <p>These are the primary brand colors to be used in all designs.</p>
      </div>

      <div className="socials-section">
        <h2>Typography</h2>
        <p>The primary font for TechStack branding is: <span style={{ fontFamily: font, fontWeight: 'bold' }}>{font}</span></p>
        <p>Apply this font for consistent readability and brand recognition.</p>
      </div>
    </div>
  );
};

export default Socials;
