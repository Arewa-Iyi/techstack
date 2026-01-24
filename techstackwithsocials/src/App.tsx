import React from 'react';
import './App.css';
import Socials from './Socials'; // Import the Socials component

interface Item {
  title: string;
  description: string;
}

interface SectionProps {
  title: string;
  items: Item[];
}

// Data extracted from suggestions.md
const conferenceInfo = {
  title: "TechStack Conference 2026",
  description: "Elevating the future of technology, together.",
  overview: "Building on the success of 2025, the 2026 TechStack Conference will focus on improving attendee flow, enhancing digital touchpoints, and expanding programming to reflect emerging trends in AI, cloud-native development, and developer productivity.",
  sections: [
    {
      title: "Venue & Logistics",
      items: [
        { title: "Express Check-In", description: "QR-based check-in to reduce congestion." },
        { title: "Room Management", description: "Increased capacity for high-demand tracks and real-time occupancy dashboards." },
        { title: "Accessibility", description: "Quiet zones, live captioning for keynotes, and wheelchair-friendly seating." }
      ]
    },
    {
      title: "Content & Programming",
      items: [
        { title: "Track Expansion", description: "New 'AI Safety & Governance' track and hands-on labs." },
        { title: "Speaker Diversity", description: "Targeting 40% representation from underrepresented groups and a mentorship program." },
        { title: "Session Upgrades", description: "Micro-talks, live coding arenas, and 'Ask Me Anything' lounges." }
      ]
    },
    {
      title: "Technology & Digital Experience",
      items: [
        { title: "App Enhancements", description: "Personalized recommendations and in-app networking." },
        { title: "Live Streaming", description: "Improved stream quality and 48-hour replay access for all sessions." },
        { title: "Data & Analytics", description: "Post-session sentiment scoring and real-time operations dashboard." }
      ]
    },
    {
      title: "Attendee Experience",
      items: [
        { title: "Community & Networking", description: "Small-group meetups, evening social events, and mentor-matching." },
        { title: "Food & Amenities", description: "Expanded dietary options and hydration stations." },
        { title: "Sustainability", description: "Reusable signage, discounted public transit, and digital swag." }
      ]
    },
    {
      title: "Post-Conference Engagement",
      items: [
        { title: "Community Hub", description: "Year-round community hub on Discord." },
        { title: "Content Library", description: "A permanent, searchable library of session recordings." },
        { title: "Virtual 'Best Of'", description: "A free virtual event featuring the most popular sessions." }
      ]
    },
    {
        title: "Career & Professional Development",
        items: [
          { title: "Career Fair", description: "Dedicated job board within the app." },
          { title: "Headshot Booth", description: "Free professional headshot booth." },
          { title: "Resume Workshops", description: "Resume review sessions with industry experts." }
        ]
      }
  ]
};

const Header = () => (
  <header className="header">
    <div className="container">
      <h1>{conferenceInfo.title}</h1>
    </div>
  </header>
);

const Hero = () => (
  <div className="hero">
    <div className="container">
      <h2>{conferenceInfo.description}</h2>
      <p>{conferenceInfo.overview}</p>
    </div>
  </div>
);

const Section: React.FC<SectionProps> = ({ title, items }) => (
  <section className="section">
    <div className="container">
      <h3>{title}</h3>
      <ul>
        {items.map((item: Item) => (
          <li key={item.title}>
            <h4>{item.title}</h4>
            <p>{item.description}</p>
          </li>
        ))}
      </ul>
    </div>
  </section>
);

const Footer = () => (
  <footer className="footer">
    <div className="container">
      <p>&copy; 2026 TechStack Conference. All rights reserved.</p>
      <p><a href="/socials">Social Kit</a></p>
    </div>
  </footer>
);


function App() {
  const isSocialsPage = window.location.pathname === '/socials';

  return (
    <>
      <Header />
      <main>
        {isSocialsPage ? (
          <Socials />
        ) : (
          <>
            <Hero />
            {conferenceInfo.sections.map(section => (
              <Section key={section.title} title={section.title} items={section.items} />
            ))}
          </>
        )}
      </main>
      <Footer />
    </>
  )
}

export default App;